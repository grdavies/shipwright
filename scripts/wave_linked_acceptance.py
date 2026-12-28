"""One authorized acceptance operation for a corrected source after a terminal halt.

Only a trusted delivery host can supply observations, a controlled runner and
reviewed policy. No command-line manifest, plugin discovery or state override.
The predecessor stays immutable, including on failure and interruption.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
from concurrent.futures import Future
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, ContextManager, Protocol, TypeGuard


class Held(RuntimeError):
    """Fixed diagnostics only. Never expose a host receipt or source."""


def require(condition: bool, reason: str) -> None:
    if not condition:
        raise Held(reason)


def digest(value: object) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode()).hexdigest()


def pin(value: object) -> bool:
    return type(value) is str and re.fullmatch("[0-9a-f]{64}", value) is not None


@dataclass(frozen=True)
class Scope:
    """Stage one. Bind the old state and limits before selecting any source."""
    repository: str
    run: str
    phase: int
    parent: str
    cause: str
    original_source: str
    history: str
    withdrawals: str
    lease: str
    policy: str
    limits: str
    attempts: int
    budget: int
    previously_used: int
    deadline: int
    expires: int

    def identity(self) -> str:
        return digest({"operation": "linked-acceptance-v1", **asdict(self)})

    def check(self) -> None:
        pins = (self.repository, self.run, self.parent, self.original_source, self.history,
                self.withdrawals, self.lease, self.policy, self.limits)
        require(all(map(pin, pins)), "missing-evidence")
        require(type(self.cause) is str and 0 < len(self.cause) <= 256, "missing-cause")
        numbers = (self.phase, self.attempts, self.budget, self.previously_used,
                   self.deadline, self.expires)
        require(all(type(v) is int and 0 <= v < 2**63 for v in numbers), "invalid-limits")
        require(self.phase > 0 and self.attempts > 0 and self.previously_used < self.budget
                and 0 < self.expires <= self.deadline, "no-acceptance-budget")


@dataclass(frozen=True)
class Plan(Scope):
    """Stage two. Digests bind the full verified artifacts and selectors."""
    corrected_source: str
    review: str
    scan: str
    verifier: str
    cleanup: str
    cases: tuple[tuple[str, str], ...]

    def check(self) -> None:
        super().check()
        pins = (self.corrected_source, self.review, self.scan, self.verifier, self.cleanup)
        require(all(map(pin, pins)), "missing-source-evidence")
        require(self.original_source != self.corrected_source, "unchanged-source")
        require(type(self.cases) is tuple and 0 < len(self.cases) <= 4096, "invalid-roster")
        require(all(type(row) is tuple and len(row) == 2 and all(map(pin, row))
                    for row in self.cases), "invalid-case")
        require(len(dict(self.cases)) == len(self.cases), "duplicate-case")


@dataclass(frozen=True)
class Authority:
    """Only returned after the host authenticates the original source records."""
    approved_plan: str
    designation: str
    permit: str
    parent_bytes: bytes
    unmerged: bool
    retries_left: int
    distinct_operation: bool
    exclusive: bool
    withdrawn: bool
    verified_cases: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Result:
    plan: str
    # Each receipt is separately verified by the host, including real execution.
    passed: tuple[tuple[str, str], ...]
    teardown: str


class Host(Protocol):
    """Release-owned adapter. Its lock also serializes approval and withdrawal."""

    def store(self) -> Path: ...
    def guard(self, plan: Scope) -> ContextManager[Authority]: ...
    def launch(self, plan: Plan, cases: tuple[str, ...]) -> Future:
        """Nonblocking, non-reentrant submission only. Never wait here."""
        ...
    def run(self, plan: Plan, dispatch: Callable[[tuple[str, ...]], Future]) -> Result: ...
    def verify(self, plan: Plan, result: Result) -> bool: ...
    def seal(self, plan: Plan, completion: str) -> bool: ...
    def sealed(self, plan: Plan, completion: str) -> bool: ...


class ExecutionHost(Host, Protocol):
    """Only live execution requires the two additional writer operations."""

    def consume_admission(self, plan: Plan, slot: str, permit: str) -> bool:
        """Consume the exact live confirmation under the writer guard, before claim."""
        ...
    def confirm_claim(self, plan: Plan, slot: str, fingerprint: str) -> bool:
        """Independently read back the durable claim and current live continuity."""
        ...


def _supports_execution(host: Host) -> TypeGuard[ExecutionHost]:
    return callable(getattr(host, "consume_admission", None)) and callable(
        getattr(host, "confirm_claim", None)
    )


def _unique(pairs: list) -> dict:
    result = dict(pairs)
    require(len(result) == len(pairs), "ambiguous-parent")
    return result


def _parent(plan: Scope, raw: bytes) -> None:
    require(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == plan.parent,
            "parent-changed")
    try:
        state = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique)
        phase = state["phases"][str(plan.phase)]
        used = state["remediationAttempts"][str(plan.phase)]
        require(state["verdict"] == "blocked" and state["cause"] == plan.cause
                and state["budgetHalt"] is True and state["nextAction"] == "halt-blocked"
                and type(used) is int and used == plan.attempts
                and phase["status"] == "blocked" and phase.get("mergeCommit") is None
                and not state.get("mergeQueue") and not state.get("mergeJournal"),
                "parent-not-terminal")
    except (ValueError, TypeError, AttributeError, KeyError, RecursionError):
        raise Held("invalid-parent") from None


def validate(plan: Scope, authority: Authority, *, operational: bool = True) -> None:
    plan.check()
    require(type(authority) is Authority and authority.withdrawn is False, "authority-held")
    _parent(plan, authority.parent_bytes)
    require(authority.unmerged is True
            and type(authority.retries_left) is int and authority.retries_left == 0
            and authority.distinct_operation is True and authority.exclusive is True,
            "ineligible-parent")
    require(authority.approved_plan == plan.identity(), "authority-mismatch")
    if type(plan) is Plan:
        require(authority.verified_cases == plan.cases, "missing-case-authority")
        if operational:
            require(pin(authority.designation) and pin(authority.permit)
                    and authority.permit != authority.designation, "missing-authority")
    else:
        require(authority.permit == authority.designation == "" and authority.verified_cases == (), "unexpected-authority")
    require(time.time() < plan.expires, "deadline-expired")


def _record(directory: Path, name: str, payload: dict) -> None:
    # The host owns the pre-existing directory, independent of source and runner.
    # A partial file consumes the slot forever. There is no recovery-by-overwrite.
    resource = directory / name
    raw = (json.dumps(payload, sort_keys=True) + "\n").encode()
    try:
        fd = os.open(resource, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        parent_fd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(parent_fd)
        finally:
            os.close(parent_fd)
    except OSError:
        raise Held("record-unavailable") from None


def _valid_result(plan: Plan, result: Result) -> bool:
    if type(result) is not Result or result.plan != plan.identity() or not pin(result.teardown):
        return False
    if type(result.passed) is not tuple or len(result.passed) != len(plan.cases):
        return False
    return (all(type(row) is tuple and len(row) == 2 and row[0] == expected[0] and pin(row[1])
                for row, expected in zip(result.passed, plan.cases))
            and len({r[1] for r in result.passed}) == len(plan.cases))


def _absent(path: Path) -> bool:
    try:
        path.lstat()
    except FileNotFoundError:
        return True
    except OSError:
        raise Held("store-unavailable") from None
    return False


def _matches(directory: Path, name: str, payload: dict) -> bool:
    path = directory / name
    if path.is_symlink() or not path.is_file():
        return False
    with path.open("rb") as stream:
        return stream.read(4097) == (json.dumps(payload, sort_keys=True) + "\n").encode()


def linked_acceptance(plan: Scope, host: Host, *, execute: bool = False,
                      completed: Result | None = None) -> str:
    """Use one permanent slot per original run and phase, across all proposals."""
    require(type(plan) in (Scope, Plan) and type(execute) is bool, "invalid-request")
    plan.check()
    directory = host.store()
    require(directory.is_absolute() and directory.is_dir()
            and directory.resolve(strict=True) == directory, "store-unavailable")
    prefix = digest([plan.repository, plan.run, plan.phase])
    claim, final = prefix + ".claim", prefix + ".result"
    with host.guard(plan) as auth:
        validate(plan, auth, operational=execute or completed is not None)
        require(directory == host.store(), "store-changed")
        if type(plan) is Scope:
            require(not execute and completed is None, "inspection-only")
            require(all(_absent(directory / f) for f in (claim, final)), "already-linked")
            return "eligible-for-preparation"
        record = {"schema": 1, "plan": plan.identity(), "parent": plan.parent,
                  "permit": auth.permit, "designation": auth.designation, "attempts": plan.attempts, "retryCharge": 0,
                  "acceptanceUsed": plan.previously_used + 1, "acceptanceLimit": plan.budget,
                  "expires": plan.expires}
        if completed is not None:
            require(not execute and _valid_result(plan, completed), "invalid-completion")
            expected = {"claim": digest(record), "status": "accepted",
                        "evidence": digest(asdict(completed))}
            require(_matches(directory, claim, record) and _matches(directory, final, expected)
                    and host.sealed(plan, digest(expected)) is True
                    and host.verify(plan, completed) is True, "unverified-completion")
            validate(plan, auth)
            return "verified-for-handoff"
        require(all(_absent(directory / f) for f in (claim, final)), "already-linked")
        if not execute:
            return "eligible"

        if not _supports_execution(host):
            raise Held("host-contract-unavailable")
        consume_admission = host.consume_admission
        confirm_claim = host.confirm_claim
        fingerprint = digest(record)
        require(consume_admission(plan, prefix, auth.permit) is True, "admission-held")
        validate(plan, auth)
        require(directory == host.store() and _absent(directory / claim)
                and _absent(directory / final), "authority-changed")
        _record(directory, claim, record)

    tickets: list[Future] = []
    remaining = {case for case, _ in plan.cases}
    active = True
    interrupted = False

    def revalidate(current: Authority) -> None:
        validate(plan, current)
        require(current == auth and host.store() == directory
                and _matches(directory, claim, record)
                and _absent(directory / final), "authority-changed")

    def verify_claim(current: Authority) -> None:
        revalidate(current)
        require(confirm_claim(plan, prefix, fingerprint) is True, "claim-readback-held")
        revalidate(current)

    def dispatch(cases: tuple[str, ...]) -> Future:
        # Serialize each bounded submission with the host withdrawal writer.
        # The runner waits for completion outside this guard.
        nonlocal interrupted
        try:
            with host.guard(plan) as current:
                require(active and not interrupted, "closed-operation")
                verify_claim(current)
                require(type(cases) is tuple and 0 < len(cases) <= len(remaining)
                        and all(pin(k) for k in cases)
                        and len(set(cases)) == len(cases) and set(cases) <= remaining,
                        "unapproved-submission")
                remaining.difference_update(cases)
                ticket = host.launch(plan, cases)
                require(isinstance(ticket, Future), "missing-ticket")
                tickets.append(ticket)
                return ticket
        except BaseException:
            interrupted = True
            raise

    # Claim uncertainty holds the operation without invoking a runner or
    # publishing a completion. The single admission has already been spent.
    with host.guard(plan) as current:
        verify_claim(current)

    try:
        result = host.run(plan, dispatch)
        active = False
        require(_valid_result(plan, result), "incomplete-evidence")
        with host.guard(plan) as current:
            require(not interrupted and not remaining and tickets, "interrupted")
            require(all(t.done() and not t.cancelled() and t.exception(timeout=0) is None
                        for t in tickets), "unsettled-submission")
            verify_claim(current)
            require(host.verify(plan, result) is True, "verification-held")
            verify_claim(current)
            proof = {"claim": fingerprint, "status": "accepted",
                     "evidence": digest(asdict(result))}
            _record(directory, final, proof)
            validate(plan, current)
            require(host.seal(plan, digest(proof)) is True
                    and host.sealed(plan, digest(proof)) is True, "unsealed")
            validate(plan, current)
            return "accepted"
    except Exception:
        active = False
        # The claim itself is the permanent hold when authority is lost.
        # Never publish another record without current custody and authority.
        try:
            with host.guard(plan) as current:
                verify_claim(current)
                _record(directory, final, {"claim": fingerprint, "status": "incomplete"})
        except Exception:
            raise Held("uncertain-closeout") from None
        raise Held("claimed-operation-held") from None
    finally:
        active = False


@dataclass(frozen=True)
class Binding:
    """Compiled release integration, separate from one-use host decisions."""
    policy: str
    resolve: Callable[[Path, str], tuple[Scope, Host, Result | None]]


WRITER_OUTCOMES = {
    "assess": "eligible-for-preparation",
    "inspect": "eligible",
    "execute": "accepted",
    "verify": "verified-for-handoff",
}


@dataclass(frozen=True)
class WriterBinding:
    """Release client. Connect admits the local repository and pinned peer.

    The returned verb-only call must use a single authenticated exchange.
    No repository state, resolver or credentials cross the writer boundary.
    """
    policy: str
    connect: Callable[[Path, str], Callable[[str], str]]

    def request(self, root: Path, verb: str) -> str:
        require(pin(self.policy) and type(verb) is str and verb in WRITER_OUTCOMES,
                "invalid-binding")
        reply = self.connect(root, self.policy)(verb)
        require(type(reply) is str and reply == WRITER_OUTCOMES[verb], "writer-held")
        return reply


# No active policy is distributed by this change. Adding an adapter requires
# a reviewed release, not a local configuration or import path.
RELEASE: Binding | WriterBinding | None = None


def release_binding(root: Path, mode: str) -> tuple[Scope, Host, Result | None]:
    binding = RELEASE
    if type(binding) is not Binding or not pin(binding.policy):
        raise Held("no-approved-policy")
    plan, host, completed = binding.resolve(root, mode)
    expected = Scope if mode == "assess" else Plan
    require(type(plan) is expected and plan.policy == binding.policy, "different-policy")
    return plan, host, completed
