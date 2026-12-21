#!/usr/bin/env python3
"""Shared request-budget ledger for issue-derived views (PRD 046 R81, R93; PRD 066 R13)."""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator
from uuid import UUID

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import planning_paths as pp  # noqa: E402
from host_lib import load_workflow_config  # noqa: E402

from wave_json_io import StateCorruptError, read_json  # noqa: E402

LEDGER_STATE_REL = ".cursor/hooks/state/planning-request-budget.json"
RUN_LEDGER_FILE = "planning-request-budget.json"

DEFAULT_PROVIDER_CEILINGS: dict[str, dict[str, float | int]] = {
    "github-issues": {"maxCalls": 750, "maxPaginationDepth": 10, "alertThreshold": 0.8, "cacheTtlSeconds": 300},
    "gitlab-issues": {"maxCalls": 500, "maxPaginationDepth": 10, "alertThreshold": 0.8, "cacheTtlSeconds": 300},
    "jira": {"maxCalls": 300, "maxPaginationDepth": 5, "alertThreshold": 0.8, "cacheTtlSeconds": 180},
    # PRD 066 R13 — dual budgets: request count + GraphQL complexity points.
    "linear": {
        "maxCalls": 500,
        "maxComplexityPoints": 250000,
        "maxPaginationDepth": 10,
        "alertThreshold": 0.8,
        "cacheTtlSeconds": 180,
    },
    "notion": {
        "maxCalls": 300,
        "maxPaginationDepth": 5,
        "alertThreshold": 0.8,
        "cacheTtlSeconds": 180,
    },
}

BUDGET_SCHEMA_VERSION = 2
DEFAULT_QUERY_COMPLEXITY_CAP = 10000
DUAL_BUDGET_PROVIDERS = frozenset({"linear"})

SCHEDULER_RESERVE_RATIO = 0.15


class BudgetExhausted(Exception):
    """Fail-closed budget exhaustion or uncertain accounting."""


@contextmanager
def accounting_lock(path: Path) -> Iterator[None]:
    # The ledger itself is atomically replaced. Lock its stable sibling.
    path.parent.mkdir(parents=True, exist_ok=True)
    flags = os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW
    fd = os.open(path.with_suffix(".lock"), flags, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)


def read_state(path: Path) -> dict[str, Any]:
    if path.is_symlink():
        raise BudgetExhausted("refusing linked planning state")
    try:
        return read_json(path, absent_ok=False)
    except StateCorruptError as exc:
        raise BudgetExhausted("unreadable planning state") from exc


def write_state(path: Path, value: dict[str, Any]) -> None:
    # A unique sibling avoids truncating a stale or linked .tmp from an old writer.
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as f:
        tmp = Path(f.name)
        try:
            json.dump(value, f, indent=2, allow_nan=False)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
            f.close()
            os.replace(tmp, path)
            fd = os.open(path.parent, os.O_RDONLY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        finally:
            tmp.unlink(missing_ok=True)


def valid_session(value: Any) -> bool:
    try:
        return isinstance(value, str) and str(UUID(value, version=4)) == value
    except ValueError:
        return False


def require_operator(path: Path) -> None:
    # Local planning is a single-OS-user operation. Session labels identify
    # windows only. Never accept shared writable state or a different owner.
    root = path.parents[3]
    if path != root / LEDGER_STATE_REL:
        raise BudgetExhausted("not a standalone planning ledger")
    for item in (root, *path.parents[:3], path, path.with_name("planning-autonomy.json")):
        try:
            st = item.lstat()
        except OSError as exc:
            raise BudgetExhausted("unavailable planning state") from exc
        if item.is_symlink() or st.st_uid != os.geteuid() or st.st_mode & 0o022:
            raise BudgetExhausted("standalone planning requires operator-owned state")


def active_session(path: Path) -> str:
    require_operator(path)
    state = read_state(path.with_name("planning-autonomy.json"))
    session = state.get("sessionId")
    try:
        if (not valid_session(session)
                or state.get("halted") is not False
                or type(state.get("mutationCount")) is not int or state["mutationCount"] < 0):
            raise ValueError
    except ValueError as exc:
        raise BudgetExhausted("missing or halted planning session") from exc
    return session


def standalone() -> bool:
    return not any(os.environ.get(key) for key in (
        "SW_RUN_DIR", "SW_PHASE_SLUG", "SW_PHASE_ID", "SW_PHASE_MODE"
    ))


def window_start(ledger: dict[str, Any], total: int) -> tuple[int, str | None]:
    history = ledger.get("standaloneRenewals", [])
    if not isinstance(history, list) or ("standaloneRenewals" in ledger and not history):
        raise BudgetExhausted("invalid renewal history")
    start = 0
    current = None
    used: set[str] = set()
    previous_max = previous_bulk = 0
    for row in history:
        if not isinstance(row, dict):
            raise BudgetExhausted("invalid renewal record")
        session = row.get("sessionId")
        end, limit = row.get("cumulativeCalls"), row.get("bulkCeiling")
        previous = row.get("previousLedgerSha256")
        maximum = row.get("maxCalls")
        if type(maximum) is not int or maximum < 2:
            raise BudgetExhausted("invalid renewal limit")
        bulk = maximum - max(1, int(maximum * SCHEDULER_RESERVE_RATIO))
        legacy = row.get("legacyTotal")
        try:
            stamp = datetime.fromisoformat(row["renewedAt"])
        except (KeyError, TypeError, ValueError) as exc:
            raise BudgetExhausted("invalid renewal timestamp") from exc
        if (not valid_session(session) or session in used
                or stamp.tzinfo != timezone.utc or stamp.isoformat() != row["renewedAt"]
                or limit != bulk
                or not isinstance(previous, str) or len(previous) != 64
                or any(c not in "0123456789abcdef" for c in previous)
                or row.get("provider") != "github-issues"
                or type(end) is not int or type(limit) is not int
                or end < start + (previous_bulk or bulk) or end > total
                or (current is not None and end - start > previous_max)
                or (current is None and end > maximum and (type(legacy) is not int or legacy != end))
                or ("legacyTotal" in row and (current is not None or end <= maximum))):
            raise BudgetExhausted("invalid renewal boundary")
        previous_max, previous_bulk = maximum, bulk
        used.add(session)
        start, current = end, session
    if current and total - start > previous_max:
        raise BudgetExhausted("renewed window exceeded")
    return start, current


def renew(root: Path, expected: str, session: str, legacy_total: int | None = None) -> dict[str, Any]:
    path = root / LEDGER_STATE_REL
    with accounting_lock(path):
        cfg = load_workflow_config(root)
        ledger = load_ledger(root)
        budget = RequestBudgetLedger._from_snapshot(root, "github-issues", cfg, ledger)
        if budget._path != path:
            raise BudgetExhausted("not a standalone budget")
        check_scope(root, budget, cfg)
        configured = _provider_budget_cfg(cfg, "github-issues")
        maximum = int(configured["maxCalls"])
        bulk = maximum - max(1, int(maximum * SCHEDULER_RESERVE_RATIO))
        if active_session(path) != session:
            raise BudgetExhausted("planning session mismatch")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise BudgetExhausted("ledger changed since status")
        providers = ledger.setdefault("providers", {})
        if "github-issues" not in providers:
            # One atomic migration for pre-provider, count-only GitHub ledgers.
            if ("operations" not in ledger or ledger.get("provider", "github-issues") != "github-issues"
                    or ledger.get("countsOnly", True) is not True or "complexity" in ledger):
                raise BudgetExhausted("cannot establish legacy GitHub accounting")
            ledger["provider"] = "github-issues"
            providers["github-issues"] = {"operations": ledger["operations"], "countsOnly": True}
        github = providers["github-issues"]
        if github.get("countsOnly") is not True or "complexity" in github:
            raise BudgetExhausted("missing count-only GitHub accounting")
        if "provider" not in ledger:
            ledger["provider"] = "github-issues"
            ledger["operations"] = github["operations"]
        total, start = budget.total_charged, budget._start
        history = ledger.setdefault("standaloneRenewals", [])
        if any(r["sessionId"] == session for r in history):
            raise BudgetExhausted("planning session already renewed")
        if maximum < 2:
            raise BudgetExhausted("renewal requires a positive scheduler reserve and bulk allowance")
        if not history and total > maximum:
            if type(legacy_total) is not int or legacy_total != total:
                raise BudgetExhausted("confirm the exact legacy cumulative count before migration")
        elif legacy_total is not None:
            raise BudgetExhausted("legacy migration does not apply")
        if total - start < (history[-1]["bulkCeiling"] if history else bulk):
            raise BudgetExhausted("bulk allowance remains")
        record = {
            "provider": "github-issues", "sessionId": session,
            "cumulativeCalls": total, "bulkCeiling": bulk, "maxCalls": maximum,
            "previousLedgerSha256": expected,
            "renewedAt": datetime.now(timezone.utc).isoformat(),
        }
        if legacy_total is not None:
            record["legacyTotal"] = legacy_total
        history.append(record)
        window_start(ledger, total)
        try:
            write_state(path, ledger)
            if read_state(path) != ledger:
                raise BudgetExhausted("renewal readback failed")
        except (ValueError, OSError, BudgetExhausted) as exc:
            raise BudgetExhausted("renewal outcome uncertain: reconcile receipt via status") from exc
        return record


def ledger_path(root: Path) -> Path:
    repo_root = pp.git_root(root)
    run_dir = (os.environ.get("SW_RUN_DIR") or "").strip()
    if run_dir:
        run_path = Path(run_dir)
        if not run_path.is_absolute():
            run_path = repo_root / run_path
        return run_path / RUN_LEDGER_FILE
    phase_slug = (os.environ.get("SW_PHASE_SLUG") or "").strip()
    if phase_slug:
        return repo_root / ("." + "cursor") / "sw-deliver-runs" / phase_slug / RUN_LEDGER_FILE
    return repo_root / LEDGER_STATE_REL


def _provider_budget_cfg(cfg: dict[str, Any], provider: str) -> dict[str, float | int]:
    planning = cfg.get("planning") if isinstance(cfg.get("planning"), dict) else {}
    store = planning.get("store") if isinstance(planning.get("store"), dict) else {}
    raw = store.get("requestBudget")
    if isinstance(raw, dict) and provider in raw and isinstance(raw[provider], dict):
        merged = dict(DEFAULT_PROVIDER_CEILINGS.get(provider, DEFAULT_PROVIDER_CEILINGS["github-issues"]))
        merged.update({k: v for k, v in raw[provider].items() if k in merged or k in {"cacheTtlSeconds", "maxComplexityPoints"}})
        return merged
    return dict(DEFAULT_PROVIDER_CEILINGS.get(provider, DEFAULT_PROVIDER_CEILINGS["github-issues"]))


def load_ledger(root: Path) -> dict[str, Any]:
    path = ledger_path(root)
    try:
        path.lstat()
    except FileNotFoundError:
        return {"version": 1, "operations": {}, "alerts": []}
    data = read_state(path)
    if "operations" not in data and not data.get("providers"):
        raise BudgetExhausted("missing accounting data")
    return data


def save_ledger(root: Path, ledger: dict[str, Any]) -> None:
    write_state(ledger_path(root), ledger)


def _counts(value: Any) -> dict[str, int]:
    if not isinstance(value, dict) or any(type(n) is not int or n < 0 for n in value.values()):
        raise BudgetExhausted("invalid request accounting")
    return value


def _provider_ledger_slices(ledger: dict[str, Any], provider: str) -> tuple[dict[str, int], dict[str, int]]:
    """Validate before selecting a slice. The legacy mirror belongs to one provider only."""
    providers = ledger.get("providers", {})
    if not isinstance(providers, dict) or not isinstance(ledger.get("alerts", []), list):
        raise BudgetExhausted("invalid provider accounting")
    mirror = ledger.get("provider", "github-issues")
    if not isinstance(mirror, str) or not mirror:
        raise BudgetExhausted("invalid provider mirror")
    ops = _counts(ledger.get("operations", {}))
    complexity = _counts(ledger.get("complexity", {}))
    for name, entry in providers.items():
        if not isinstance(entry, dict) or ("countsOnly" in entry and type(entry["countsOnly"]) is not bool):
            raise BudgetExhausted("invalid provider entry")
        _counts(entry.get("operations"))
        _counts(entry.get("complexity", {}))
        if (entry.get("countsOnly") is False or name in DUAL_BUDGET_PROVIDERS) and "complexity" not in entry:
            raise BudgetExhausted("missing complexity accounting")
    if mirror in DUAL_BUDGET_PROVIDERS and "provider" in ledger and "complexity" not in ledger:
        raise BudgetExhausted("missing legacy complexity accounting")
    if ("provider" in ledger or "complexity" in ledger) and "operations" not in ledger:
        raise BudgetExhausted("missing provider mirror")
    if mirror in providers and "operations" in ledger and providers[mirror]["operations"] != ops:
        raise BudgetExhausted("inconsistent provider mirror")
    if ("complexity" in ledger and mirror in providers
            and providers[mirror].get("complexity", {}) != complexity):
        raise BudgetExhausted("inconsistent complexity mirror")
    if "standaloneRenewals" in ledger and (
        "provider" not in ledger or mirror not in providers
        or providers.get("github-issues", {}).get("countsOnly") is not True
    ):
        raise BudgetExhausted("inconsistent renewed ledger")
    if provider in providers:
        entry = providers[provider]
        return entry["operations"], entry.get("complexity", {})
    if provider == mirror:
        return ops, complexity
    return {}, {}


def check_scope(root: Path, budget: "RequestBudgetLedger", cfg: dict[str, Any]) -> None:
    store = (cfg.get("planning") or {}).get("store") or {}
    if (not standalone() or budget._path != root / LEDGER_STATE_REL or budget.dual_budget
            or store.get("backend") != "issue-store" or store.get("issuesProvider") != "github-issues"):
        raise BudgetExhausted("renewal requires standalone GitHub issue planning")


@dataclass
class RequestBudgetLedger:
    root: Path
    provider: str
    max_calls: int
    max_pagination_depth: int
    alert_threshold: float
    cache_ttl_seconds: int
    scheduler_reserve: int
    max_complexity_points: int
    _operations: dict[str, int]
    _complexity: dict[str, int]
    _path: Path
    _start: int
    _session: str | None

    @classmethod
    def from_config(cls, root: Path, provider: str) -> "RequestBudgetLedger":
        worktree = pp.git_root(root)
        return cls._from_snapshot(worktree, provider, load_workflow_config(worktree), load_ledger(worktree))

    @classmethod
    def _from_snapshot(cls, root: Path, provider: str, cfg: dict[str, Any],
                       ledger: dict[str, Any]) -> "RequestBudgetLedger":
        budget = _provider_budget_cfg(cfg, provider)
        max_calls = int(budget.get("maxCalls", 500))
        reserve = max(1, int(max_calls * SCHEDULER_RESERVE_RATIO))
        # Old single-provider files have no tag. Resolve it once before
        # selecting or persisting a different provider's slice.
        if "provider" not in ledger and (ledger.get("operations") or ledger.get("complexity")):
            store = (cfg.get("planning") or {}).get("store") or {}
            owner = store.get("issuesProvider")
            if not isinstance(owner, str) or owner not in DEFAULT_PROVIDER_CEILINGS:
                raise BudgetExhausted("ambiguous legacy accounting owner")
            if "standaloneRenewals" in ledger:
                raise BudgetExhausted("missing renewed provider mirror")
            ledger["provider"] = owner
        ops, complexity = _provider_ledger_slices(ledger, provider)
        start, session = 0, None
        if "standaloneRenewals" in ledger:
            counts = ledger["providers"]["github-issues"]["operations"]
            window = window_start(ledger, sum(counts.values()))
            if provider == "github-issues":
                start, session = window
        if session:
            # A configuration increase takes effect only on a later window.
            # A reduction is immediate and cannot alter a prior receipt.
            max_calls = min(max_calls, ledger["standaloneRenewals"][-1]["maxCalls"])
            reserve = max(1, int(max_calls * SCHEDULER_RESERVE_RATIO))
        return cls(
            _path=ledger_path(root), _start=start, _session=session,
            root=root,
            provider=provider,
            max_calls=max_calls,
            max_pagination_depth=int(budget.get("maxPaginationDepth", 10)),
            alert_threshold=float(budget.get("alertThreshold", 0.8)),
            cache_ttl_seconds=int(budget.get("cacheTtlSeconds", 300)),
            scheduler_reserve=reserve,
            max_complexity_points=int(budget.get("maxComplexityPoints", 0)),
            _operations={str(k): int(v) for k, v in ops.items()},
            _complexity={str(k): int(v) for k, v in complexity.items()},
        )

    @property
    def dual_budget(self) -> bool:
        return self.provider in DUAL_BUDGET_PROVIDERS or self.max_complexity_points > 0

    @property
    def total_charged(self) -> int:
        return sum(self._operations.values())

    @property
    def total_complexity_charged(self) -> int:
        return sum(self._complexity.values())

    def bulk_ceiling(self) -> int:
        return max(1, self.max_calls - self.scheduler_reserve)

    def complexity_ceiling(self) -> int:
        if self.max_complexity_points <= 0:
            return 0
        reserve = max(1, int(self.max_complexity_points * SCHEDULER_RESERVE_RATIO))
        return max(1, self.max_complexity_points - reserve)

    def charge(self, operation: str, count: int = 1, *, complexity: int = 0, critical: bool = False) -> None:
        if type(count) is not int or count < 0 or type(complexity) is not int or complexity < 0:
            raise ValueError("charges must be nonnegative integers")
        if ledger_path(self.root) != self._path:
            raise BudgetExhausted("request budget scope changed")
        with accounting_lock(self._path):
            # Reopen under the same lock used by renewal. Two simultaneous
            # charges must not overwrite one another or cross a session boundary.
            cfg = load_workflow_config(self.root)
            ledger = load_ledger(self.root)
            fresh = type(self)._from_snapshot(self.root, self.provider, cfg, ledger)
            if (fresh._start, fresh._session) != (self._start, self._session):
                raise BudgetExhausted("request window changed")
            if (any(fresh._operations.get(k, -1) < n for k, n in self._operations.items())
                    or any(fresh._complexity.get(k, -1) < n for k, n in self._complexity.items())):
                raise BudgetExhausted("accounting rolled back")
            if fresh._session:
                check_scope(self.root, fresh, cfg)
                if (os.environ.get("SW_PLANNING_SESSION_ID") != fresh._session
                        or active_session(fresh._path) != fresh._session):
                    raise BudgetExhausted("renewed allowance belongs to a different session")
            fresh._charge_locked(ledger, operation, count, complexity, critical)
            self._operations, self._complexity = fresh._operations, fresh._complexity

    def _charge_locked(self, ledger: dict[str, Any], operation: str, count: int,
                       complexity: int, critical: bool) -> None:
        if self._session and self.max_calls < 2:
            raise BudgetExhausted("renewed budget cannot preserve the scheduler reserve")
        ceiling = self.max_calls if critical else self.bulk_ceiling()
        current = self.total_charged - self._start
        next_total = current + count
        if next_total > ceiling:
            raise BudgetExhausted(
                f"index-incomplete: request budget exhausted ({next_total}/{ceiling} calls)"
            )
        if self.dual_budget and complexity:
            c_ceiling = self.max_complexity_points if critical else self.complexity_ceiling()
            next_complexity = self.total_complexity_charged + complexity
            if c_ceiling and next_complexity > c_ceiling:
                raise BudgetExhausted(
                    f"index-incomplete: complexity budget exhausted ({next_complexity}/{c_ceiling} points)"
                )
            threshold_c = int(c_ceiling * self.alert_threshold) if c_ceiling else 0
            if threshold_c and next_complexity >= threshold_c and self.total_complexity_charged < threshold_c:
                self._record_alert(ledger, operation, next_complexity, c_ceiling, dimension="complexity")
            self._complexity[operation] = self._complexity.get(operation, 0) + complexity
        threshold = int(ceiling * self.alert_threshold)
        if next_total >= threshold and current < threshold:
            self._record_alert(ledger, operation, next_total, ceiling, dimension="requests")
        self._operations[operation] = self._operations.get(operation, 0) + count
        self._persist(ledger)

    def cache_ttl(self, *, critical: bool = False) -> int:
        """Critical call-sites must bypass TTL cache and revalidate live."""
        return 0 if critical else self.cache_ttl_seconds

    def _record_alert(
        self, ledger: dict[str, Any], operation: str, charged: int, ceiling: int, *, dimension: str = "requests"
    ) -> None:
        alerts = ledger.get("alerts")
        if not isinstance(alerts, list):
            alerts = []
        alerts.append(
            {
                "operation": operation,
                "charged": charged,
                "ceiling": ceiling,
                "provider": self.provider,
                "dimension": dimension,
            }
        )
        ledger["alerts"] = alerts[-20:]

    def _persist(self, ledger: dict[str, Any]) -> None:
        providers = ledger.get("providers")
        if providers is None:
            providers = {}
        mirror = ledger.get("provider", "github-issues")
        if (mirror != self.provider and mirror not in providers
                and (ledger.get("operations") or ledger.get("complexity"))):
            # Materialize legacy counters before another provider updates the mirror.
            dual = mirror in DUAL_BUDGET_PROVIDERS or "complexity" in ledger
            providers[mirror] = {"operations": ledger["operations"], "countsOnly": not dual}
            if dual:
                providers[mirror]["complexity"] = ledger.get("complexity", {})
        entry: dict[str, Any] = dict(providers.get(self.provider, {}))
        entry["operations"] = dict(self._operations)
        if self.dual_budget:
            entry["complexity"] = dict(self._complexity)
            entry["countsOnly"] = False
            ledger["schemaVersion"] = BUDGET_SCHEMA_VERSION
        else:
            entry["countsOnly"] = True
        providers[self.provider] = entry
        ledger["providers"] = providers
        # Count-only top-level mirror for the active non-dual provider (R13/G3 byte-compat).
        if not self.dual_budget:
            ledger["operations"] = dict(self._operations)
            ledger["provider"] = self.provider
            ledger["countsOnly"] = True
            ledger.pop("complexity", None)
        else:
            # Keep an existing legacy dual mirror coherent. Other providers'
            # count-only mirrors must survive dual charges unchanged.
            if mirror == self.provider:
                ledger["provider"] = self.provider
                ledger["operations"] = dict(self._operations)
                ledger["complexity"] = dict(self._complexity)
            ledger["countsOnly"] = False
        save_ledger(self.root, ledger)

    def snapshot(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "provider": self.provider,
            "totalCharged": self.total_charged,
            "windowCharged": self.total_charged - self._start,
            "renewedFor": self._session,
            "bulkCeiling": self.bulk_ceiling(),
            "maxCalls": self.max_calls,
            "schedulerReserve": self.scheduler_reserve,
            "operations": dict(self._operations),
            "alertThreshold": self.alert_threshold,
            "cacheTtlSeconds": self.cache_ttl_seconds,
            "countsOnly": not self.dual_budget,
        }
        if self.dual_budget:
            out["schemaVersion"] = BUDGET_SCHEMA_VERSION
            out["maxComplexityPoints"] = self.max_complexity_points
            out["totalComplexityCharged"] = self.total_complexity_charged
            out["complexityCeiling"] = self.complexity_ceiling()
            out["complexity"] = dict(self._complexity)
            out["countsOnly"] = False
        return out


def plan_queries_under_complexity_cap(
    units: list[dict[str, Any]],
    *,
    max_complexity: int = DEFAULT_QUERY_COMPLEXITY_CAP,
) -> list[list[dict[str, Any]]]:
    """Split work units into batches that respect per-query complexity cap (R13)."""
    if max_complexity <= 0:
        raise ValueError("max_complexity must be positive")
    batches: list[list[dict[str, Any]]] = []
    current: list[dict[str, Any]] = []
    current_cost = 0
    for unit in units:
        estimate = int(unit.get("estimate") or 0)
        if estimate > max_complexity:
            # Single oversized unit still gets its own batch (caller must further fragment).
            if current:
                batches.append(current)
                current = []
                current_cost = 0
            batches.append([unit])
            continue
        if current and current_cost + estimate > max_complexity:
            batches.append(current)
            current = []
            current_cost = 0
        current.append(unit)
        current_cost += estimate
    if current:
        batches.append(current)
    return batches



def cmd_status(root: Path, _args: list[str]) -> None:
    worktree = pp.git_root(root)
    cfg = load_workflow_config(worktree)
    store = (cfg.get("planning") or {}).get("store") or {}
    provider = str(store.get("issuesProvider", "none"))
    path = ledger_path(root)
    prior = path.read_bytes() if path.is_file() and not path.is_symlink() else None
    state = load_ledger(root)
    ledger = RequestBudgetLedger._from_snapshot(worktree, provider, cfg, state)
    alerts = state.get("alerts", [])
    history = state.get("standaloneRenewals", [])
    if prior != (path.read_bytes() if path.is_file() and not path.is_symlink() else None):
        raise BudgetExhausted("ledger changed during status")
    print(json.dumps({
        "verdict": "pass",
        "action": "request-budget-status",
        "ledgerSha256": hashlib.sha256(prior).hexdigest() if prior is not None else None,
        "ledger": ledger.snapshot(),
        "lastRenewal": history[-1] if history else None,
        "alerts": alerts,
    }, indent=2))


def cmd_renew(root: Path, args: list[str]) -> None:
    parser = argparse.ArgumentParser(prog="planning_request_budget.py ROOT renew", allow_abbrev=False)
    parser.add_argument("--session-id", required=True)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--legacy-total", type=int)
    opts = parser.parse_args(args)
    root = pp.git_root(root)
    if not standalone():
        raise BudgetExhausted("cannot renew a run or phase")
    record = renew(root, opts.expected_sha256, opts.session_id, opts.legacy_total)
    print(json.dumps({"verdict": "pass", "action": "request-budget-renewed", "receipt": record}, indent=2))


def main(argv: list[str] | None = None) -> None:
    args = list(argv if argv is not None else sys.argv[1:])
    if len(args) < 2:
        print(json.dumps({"verdict": "fail", "error": "usage: planning_request_budget.py <root> status|renew"}))
        raise SystemExit(2)
    root = Path(args[0]).resolve()
    try:
        if args[1] == "status":
            cmd_status(root, args[2:])
        elif args[1] == "renew":
            cmd_renew(root, args[2:])
        else:
            raise ValueError(f"unknown command: {args[1]}")
    except (BudgetExhausted, ValueError, OSError) as exc:
        print(json.dumps({"verdict": "fail", "error": str(exc)}))
        raise SystemExit(2)


if __name__ == "__main__":
    main()
