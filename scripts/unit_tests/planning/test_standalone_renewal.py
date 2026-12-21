"""Standalone renewal contract. Only disposable repositories and synthetic counters."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from pathlib import Path

import pytest

scripts = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(scripts))
import planning_request_budget as budget  # noqa: E402


def run(root, *args):
    return subprocess.run([sys.executable, str(scripts / "planning_request_budget.py"), str(root), *args],
                          cwd=root, capture_output=True, text=True, timeout=20)


def read(root):
    return budget.RequestBudgetLedger.from_config(root, "github-issues")


@pytest.fixture
def project(tmp_git_repo, monkeypatch):
    for name in ("SW_PLANNING_SESSION_ID", "SW_RUN_DIR", "SW_PHASE_SLUG", "SW_PHASE_ID", "SW_PHASE_MODE"):
        monkeypatch.delenv(name, raising=False)
    root = tmp_git_repo
    config = root / ".cursor/workflow.config.json"
    config.parent.mkdir(exist_ok=True)
    config.write_text(json.dumps({"planning": {"store": {"backend": "issue-store",
        "issuesProvider": "github-issues", "requestBudget": {"github-issues": {"maxCalls": 10}}}}}))
    subprocess.run([sys.executable, str(scripts / "planning_autonomy.py"), str(root), "step"],
                   cwd=root, capture_output=True, check=True, timeout=20)
    path = budget.ledger_path(root)
    state = path.with_name("planning-autonomy.json")
    session = json.loads(state.read_text())["sessionId"]
    budget.RequestBudgetLedger.from_config(root, "linear").charge("query", complexity=9)
    gh = read(root)
    assert gh.bulk_ceiling() == 9
    gh.charge("prior", count=9)
    return root, path, state, session


def invoke(root, path, session, digest=None):
    digest = digest or hashlib.sha256(path.read_bytes()).hexdigest()
    return run(root, "renew", "--session-id", session, "--expected-sha256", digest)


def test_renewal_keeps_history_and_reserve(project, monkeypatch):
    root, path, state, session = project
    stale = read(root)
    before = json.loads(path.read_text())
    with pytest.raises(budget.BudgetExhausted):
        stale.charge("search")
    result = invoke(root, path, session)
    assert result.returncode == 0, result.stdout + result.stderr
    after = json.loads(path.read_text())
    assert after.pop("standaloneRenewals") == [json.loads(result.stdout)["receipt"]]
    assert after == before
    with pytest.raises(budget.BudgetExhausted):
        stale.charge("stale")
    gh = read(root)
    with pytest.raises(budget.BudgetExhausted):
        gh.charge("not-scoped")
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session + "x")
    with pytest.raises(budget.BudgetExhausted):
        gh.charge("different-session")
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    gh.charge("search", count=9)
    with pytest.raises(budget.BudgetExhausted):
        gh.charge("bulk")
    gh.charge("scheduler", critical=True)
    with pytest.raises(budget.BudgetExhausted):
        gh.charge("scheduler", critical=True)
    status = json.loads(run(root, "status").stdout)["ledger"]
    assert (status["windowCharged"], status["totalCharged"]) == (10, 19)
    assert status["renewedFor"] == session
    previous = path.read_bytes()
    assert invoke(root, path, session).returncode == 2
    assert path.read_bytes() == previous
    assert budget.RequestBudgetLedger.from_config(root, "linear").total_complexity_charged == 9


@pytest.mark.parametrize("cause", ["digest", "absent", "halt", "identity", "partial", "negative",
                                   "nonempty", "corrupt", "run", "phase", "foreign"])
def test_refuses_without_writing(project, monkeypatch, cause):
    root, path, state, session = project
    data = json.loads(path.read_text())
    digest = None
    if cause == "digest":
        digest = "0" * 64
    if cause == "absent":
        state.unlink()
    if cause == "halt":
        state.write_text(json.dumps({"sessionId": session, "halted": True}))
    if cause == "identity":
        session += "x"
    if cause == "partial":
        data["operations"] = {}
        path.write_text(json.dumps(data))
    if cause in {"negative", "nonempty"}:
        counts = {"old": -1, "other": 10} if cause == "negative" else {"old": 8}
        data["providers"]["github-issues"]["operations"] = data["operations"] = counts
        path.write_text(json.dumps(data))
    if cause == "corrupt":
        path.write_text("{")
    if cause in {"run", "phase"}:
        monkeypatch.setenv("SW_RUN_DIR" if cause == "run" else "SW_PHASE_SLUG", "fixture")
    if cause == "foreign":
        config = root / ".cursor/workflow.config.json"
        config.write_text(config.read_text().replace("github-issues", "linear"))
    previous = path.read_bytes()
    result = invoke(root, path, session, digest)
    assert result.returncode == 2 and json.loads(result.stdout)["verdict"] == "fail"
    assert path.read_bytes() == previous


def test_concurrent_renew_and_charge(project, monkeypatch):
    root, path, state, session = project
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: invoke(root, path, session, digest), range(2)))
    assert sorted(r.returncode for r in results) == [0, 2]
    assert len(json.loads(path.read_text())["standaloneRenewals"]) == 1
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    writers = [read(root) for _ in range(4)]
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda w: w.charge("lookup"), writers))
    assert read(root).total_charged == 13
    state.write_text(json.dumps({"sessionId": session, "halted": True}))
    with pytest.raises(budget.BudgetExhausted):
        read(root).charge("late")


@pytest.mark.parametrize("fault", ["late", "history", "mirror", "scope", "credit"])
def test_renewed_charge_refuses_drift(project, monkeypatch, fault):
    root, path, state, session = project
    assert invoke(root, path, session).returncode == 0
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    gh = read(root)
    value = json.loads(path.read_text())
    if fault == "history":
        value["standaloneRenewals"][0]["cumulativeCalls"] += 1
        path.write_text(json.dumps(value))
    if fault == "mirror":
        value["operations"] = {}
        path.write_text(json.dumps(value))
    if fault == "late":
        state.unlink()
    if fault == "scope":
        monkeypatch.setenv("SW_PHASE_MODE", "1")
    before = path.read_bytes()
    with pytest.raises(ValueError if fault == "credit" else budget.BudgetExhausted):
        gh.charge("test", count=-1 if fault == "credit" else 1)
    assert path.read_bytes() == before


def test_charge_from_nested_project_directory(project, monkeypatch):
    root, path, state, session = project
    assert invoke(root, path, session).returncode == 0
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    nested = root / "work"
    nested.mkdir()
    read(nested).charge("lookup")
    assert read(root).snapshot()["windowCharged"] == 1
    assert read(root).total_charged == 10


def test_mixed_provider_entries_preserve_github(project, monkeypatch):
    root, path, state, session = project
    # Both count-only providers share a legacy mirror, not an allowance.
    other = budget.RequestBudgetLedger.from_config(root, "gitlab-issues")
    assert other.total_charged == 0
    other.charge("other-before")
    assert invoke(root, path, session).returncode == 0
    other.charge("other-after")
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    read(root).charge("index")
    assert read(root).total_charged == 10
    assert budget.RequestBudgetLedger.from_config(root, "gitlab-issues").total_charged == 2


@pytest.mark.parametrize("provider,field", [
    ("github-issues", "operations"), ("linear", "operations"), ("linear", "complexity"),
])
def test_invalid_existing_counters_are_never_reinitialized(project, provider, field):
    root, path, state, session = project
    writer = budget.RequestBudgetLedger.from_config(root, provider)
    data = json.loads(path.read_text())
    data["providers"][provider][field] = []
    path.write_text(json.dumps(data))
    previous = path.read_bytes()
    with pytest.raises(budget.BudgetExhausted):
        writer.charge("query")
    assert path.read_bytes() == previous


@pytest.mark.parametrize("key,value", [
    ("renewedAt", None), ("renewedAt", "2025-12-12"), ("bulkCeiling", 1),
    ("maxCalls", 20), ("sessionId", "not-an-id"), ("previousLedgerSha256", "a" * 63),
])
def test_history_validation(project, key, value):
    root, path, state, session = project
    assert invoke(root, path, session).returncode == 0
    data = json.loads(path.read_text())
    data["standaloneRenewals"][0][key] = value
    path.write_text(json.dumps(data))
    before = path.read_bytes()
    with pytest.raises(budget.BudgetExhausted):
        read(root)
    assert path.read_bytes() == before


def test_no_shared_writable_or_foreign_state(project, monkeypatch):
    root, path, state, session = project
    before = path.read_bytes()
    state.chmod(0o620)
    assert invoke(root, path, session).returncode == 2
    assert path.read_bytes() == before
    state.chmod(0o600)
    assert invoke(root, path, session).returncode == 0
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    monkeypatch.setattr(budget.os, "geteuid", lambda: -1)
    with pytest.raises(budget.BudgetExhausted):
        read(root).charge("query")


def test_status_recovers_exact_receipt_after_ack_failure(project, monkeypatch):
    root, path, state, session = project
    prior = hashlib.sha256(path.read_bytes()).hexdigest()
    commit = budget.write_state

    def lost_ack(p, value):
        commit(p, value)
        raise OSError("lost acknowledgment")

    monkeypatch.setattr(budget, "write_state", lost_ack)
    with pytest.raises(budget.BudgetExhausted, match="uncertain"):
        budget.renew(root, prior, session)
    receipt = json.loads(run(root, "status").stdout)["lastRenewal"]
    assert (receipt["previousLedgerSha256"], receipt["sessionId"]) == (prior, session)
    assert invoke(root, path, session, prior).returncode == 2


def test_scheduler_charge_and_renew_linearize(project):
    root, path, state, session = project
    prior = hashlib.sha256(path.read_bytes()).hexdigest()
    writer = read(root)
    with ThreadPoolExecutor(max_workers=2) as pool:
        renewal = pool.submit(invoke, root, path, session, prior)
        charge = pool.submit(writer.charge, "scheduler", critical=True)
        code = renewal.result().returncode
        if code == 0:
            with pytest.raises(budget.BudgetExhausted):
                charge.result()
            assert read(root).total_charged == 9
        else:
            assert code == 2 and charge.result() is None
            assert read(root).total_charged == 10
            assert "standaloneRenewals" not in json.loads(path.read_text())


def test_two_processes_compete_for_last_call(project, monkeypatch):
    root, path, state, session = project
    assert invoke(root, path, session).returncode == 0
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    read(root).charge("preload", count=8)
    body = """import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import planning_request_budget as b
try:
    b.RequestBudgetLedger.from_config(Path.cwd(), "github-issues").charge("last")
except b.BudgetExhausted:
    sys.exit(3)
"""
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: subprocess.run(
            [sys.executable, "-B", "-c", body, str(scripts)], cwd=root, timeout=20), range(2)))
    assert sorted(r.returncode for r in results) == [0, 3]
    assert read(root).total_charged == 18


def test_native_halt_serializes_with_budget(project):
    import planning_autonomy as autonomy

    root, path, state, session = project
    current = autonomy.load_state(root)
    with ThreadPoolExecutor(max_workers=1) as pool:
        with budget.accounting_lock(path):
            halt = pool.submit(autonomy.save_state, root, dict(current, halted=True))
            with pytest.raises(TimeoutError):
                halt.result(timeout=0.1)
        halt.result(timeout=5)
    with pytest.raises(SystemExit):
        autonomy.save_state(root, current)
    assert invoke(root, path, session).returncode == 2
    assert "standaloneRenewals" not in json.loads(path.read_text())


def test_legacy_dual_mirror_survives_consecutive_charges(project):
    root, path, state, session = project
    path.write_text(json.dumps({"provider": "linear", "operations": {"old": 2},
                                "complexity": {"old": 40}, "countsOnly": False}))
    for i in range(2):
        client = budget.RequestBudgetLedger.from_config(root, "linear")
        client.charge("new", complexity=7)
        after = budget.RequestBudgetLedger.from_config(root, "linear")
        assert after.total_charged == 3 + i
        assert after.total_complexity_charged == 47 + 7 * i
    read(root).charge("index")
    client = budget.RequestBudgetLedger.from_config(root, "linear")
    assert (client.total_charged, client.total_complexity_charged) == (4, 54)
    assert read(root).total_charged == 1


@pytest.mark.parametrize("cause", ["missing", "rollback", "empty"])
def test_observed_ledger_cannot_regress(project, cause):
    root, path, state, session = project
    client = read(root)
    if cause == "missing":
        path.unlink()
    elif cause == "rollback":
        data = json.loads(path.read_text())
        data["providers"]["github-issues"]["operations"] = data["operations"] = {"prior": 7}
        path.write_text(json.dumps(data))
    else:
        path.write_text("{}")
    previous = path.read_bytes() if path.exists() else None
    with pytest.raises(budget.BudgetExhausted):
        client.charge("new")
    assert (path.read_bytes() if path.exists() else None) == previous

@pytest.mark.parametrize("total", [9, 10, 11])
def test_legacy_capacity_requires_exact_migration_total(project, total):
    root, path, state, session = project
    data = json.loads(path.read_text())
    data["providers"]["github-issues"]["operations"] = data["operations"] = {"old": total}
    path.write_text(json.dumps(data))
    prior = path.read_bytes()
    digest = hashlib.sha256(prior).hexdigest()
    assert run(root, "renew", "--session-id", session, "--expected-sha256", digest,
               "--legacy-total", "12").returncode == 2
    assert path.read_bytes() == prior
    if total > 10:
        assert invoke(root, path, session).returncode == 2
        assert path.read_bytes() == prior
        assert run(root, "renew", "--session-id", session, "--expected-sha256", digest,
                   "--legacy-total", str(total)).returncode == 0
    else:
        assert invoke(root, path, session).returncode == 0
    assert read(root).total_charged == total


def test_distinct_session_boundaries_and_limit_changes(project, monkeypatch):
    from uuid import uuid4

    root, path, state, session = project
    assert invoke(root, path, session).returncode == 0
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", session)
    read(root).charge("new", count=9)
    config = root / ".cursor/workflow.config.json"
    config.write_text(config.read_text().replace('"maxCalls": 10', '"maxCalls": 20'))
    assert read(root).max_calls == 10
    # Simulate independently issued new state. Renewal cannot issue a session.
    successor = str(uuid4())
    state.write_text(json.dumps(dict(json.loads(state.read_text()), sessionId=successor)))
    assert invoke(root, path, successor).returncode == 0
    assert invoke(root, path, successor).returncode == 2
    with pytest.raises(budget.BudgetExhausted):
        read(root).charge("old-session")
    monkeypatch.setenv("SW_PLANNING_SESSION_ID", successor)
    read(root).charge("new", count=17)
    with pytest.raises(budget.BudgetExhausted):
        read(root).charge("over")
    read(root).charge("critical", count=3, critical=True)
    assert read(root).total_charged == 38
    assert budget.RequestBudgetLedger.from_config(root, "linear").total_complexity_charged == 9


def test_concurrent_session_edits_preserve_halt(project):
    import planning_autonomy as autonomy

    root, path, state, session = project
    first, stale, halt = (autonomy.load_state(root) for _ in range(3))
    first["mutationCount"] = stale["mutationCount"] = 1
    autonomy.save_state(root, first)
    with pytest.raises(SystemExit):
        autonomy.save_state(root, stale)
    halt["halted"] = True
    autonomy.save_state(root, halt)
    persisted = autonomy.load_state(root)
    assert persisted["halted"] is True and persisted["mutationCount"] == 1
    assert invoke(root, path, session).returncode == 2


def test_implicit_github_mirror_conflict(project):
    root, path, state, session = project
    data = json.loads(path.read_text())
    del data["provider"]
    data["operations"] = {"old": 2}
    path.write_text(json.dumps(data))
    with pytest.raises(budget.BudgetExhausted):
        read(root)


def test_fresh_dual_github_accounting(tmp_git_repo, monkeypatch):
    for name in ("SW_RUN_DIR", "SW_PHASE_SLUG"):
        monkeypatch.delenv(name, raising=False)
    config = tmp_git_repo / ".cursor/workflow.config.json"
    config.parent.mkdir(exist_ok=True)
    config.write_text(json.dumps({"planning": {"store": {"backend": "issue-store",
        "issuesProvider": "github-issues", "requestBudget": {
            "github-issues": {"maxCalls": 10, "maxComplexityPoints": 200}
        }}}}))
    for _ in range(2):
        read(tmp_git_repo).charge("index", complexity=5)
    status = json.loads(run(tmp_git_repo, "status").stdout)["ledger"]
    assert status["totalCharged"] == 2
    assert status["totalComplexityCharged"] == 10


def test_native_legacy_session_migration(project):
    root, path, state, session = project
    legacy = json.loads(state.read_text())
    del legacy["sessionId"]
    state.write_text(json.dumps(legacy))
    subprocess.run([sys.executable, str(scripts / "planning_autonomy.py"), str(root), "step"],
                   cwd=root, capture_output=True, check=True, timeout=20)
    migrated = json.loads(state.read_text())
    assert budget.valid_session(migrated["sessionId"])
    assert migrated["mutationCount"] == legacy["mutationCount"]
    assert migrated["halted"] == legacy["halted"]


@pytest.mark.parametrize("named", [True, False])
@pytest.mark.parametrize("total", [9, 11])
def test_pre_provider_github_ledger(project, named, total):
    root, path, state, session = project
    legacy = {"version": 1, "operations": {"old": total}, "alerts": []}
    if named:
        legacy.update({"provider": "github-issues", "countsOnly": True})
    path.write_text(json.dumps(legacy))
    opts = ["--legacy-total", str(total)] if total > 10 else []
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert run(root, "renew", "--session-id", session, "--expected-sha256", digest, *opts).returncode == 0
    after = json.loads(path.read_text())
    assert after["operations"] == after["providers"]["github-issues"]["operations"] == {"old": total}
    assert read(root).snapshot()["windowCharged"] == 0


def test_non_github_charge_checks_shared_history(project):
    root, path, state, session = project
    assert invoke(root, path, session).returncode == 0
    writer = budget.RequestBudgetLedger.from_config(root, "linear")
    data = json.loads(path.read_text())
    data["standaloneRenewals"][0]["cumulativeCalls"] = 1
    path.write_text(json.dumps(data))
    before = path.read_bytes()
    with pytest.raises(budget.BudgetExhausted):
        writer.charge("query", complexity=7)
    assert path.read_bytes() == before


@pytest.mark.parametrize("provider", ["gitlab-issues", "jira", "notion"])
def test_untagged_legacy_owner_uses_configured_provider(project, provider):
    root, path, state, session = project
    config = root / ".cursor/workflow.config.json"
    config.write_text(config.read_text().replace("github-issues", provider))
    path.write_text(json.dumps({"version": 1, "operations": {"legacy": 9}}))
    client = budget.RequestBudgetLedger.from_config(root, provider)
    assert client.total_charged == 9
    assert read(root).total_charged == 0
    read(root).charge("unrelated")
    assert budget.RequestBudgetLedger.from_config(root, provider).total_charged == 9
    assert read(root).total_charged == 1
    assert invoke(root, path, session).returncode == 2


def test_charge_reads_one_snapshot(project, monkeypatch):
    root, path, state, session = project
    writer = read(root)
    load = budget.load_ledger
    reads = []

    def tracked(p):
        reads.append(p)
        return load(p)

    monkeypatch.setattr(budget, "load_ledger", tracked)
    writer.charge("reserved", critical=True)
    assert len(reads) == 1
