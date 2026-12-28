"""Only synthetic authority, real filesystem slots and the real planner entry."""
from __future__ import annotations

import hashlib
import json
import threading
import time
from concurrent.futures import Future, ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import replace

import pytest

import wave_deliver
import wave_linked_acceptance as api
from wave_deliver_loop import run_linked_acceptance as operation


def fingerprint(raw):
    return hashlib.sha256(raw).hexdigest()


class FixtureHost:
    def __init__(self, path):
        self.directory = path.resolve()
        self.lock = threading.Lock()
        self.calls = []
        self.checks = []
        self.verify_ok = True
        self.completion = None
        self.raw = json.dumps(dict(
            verdict="blocked", cause="fixture-exhausted", budgetHalt=True,
            nextAction="halt-blocked", remediationAttempts={"5": 3},
            phases={"5": {"status": "blocked"}},
        )).encode()
        cases = tuple((api.digest(case), api.digest([case, "authority"]))
                      for case in ("local", "outage", "sandbox"))
        now = int(time.time())
        self.plan = api.Plan(
            repository=api.digest("repo"), run=api.digest("run"), phase=5,
            parent=fingerprint(self.raw), cause="fixture-exhausted",
            original_source=api.digest("before"), corrected_source=api.digest("after"),
            history=api.digest("complete history"), withdrawals=api.digest("prior withdrawal"),
            lease=api.digest("lease generation"), policy=api.digest("policy"),
            limits=api.digest("all limits"), review=api.digest("review"),
            scan=api.digest("range"), verifier=api.digest("verifier"),
            cleanup=api.digest("teardown plan"), attempts=3, budget=1,
            previously_used=0, deadline=now+120, expires=now+90, cases=cases)
        self.authority = api.Authority(
            approved_plan=self.plan.identity(), designation=api.digest("designation"),
            permit=api.digest("permit"),
            parent_bytes=self.raw, unmerged=True, retries_left=0,
            distinct_operation=True, exclusive=True, withdrawn=False, verified_cases=cases)
        self.result = api.Result(self.plan.identity(),
                                 tuple((k, api.digest([k, "result"])) for k, _ in cases),
                                 api.digest("verified teardown"))

    def store(self):
        return self.directory

    @contextmanager
    def guard(self, plan):
        with self.lock:
            yield self.authority

    def consume_admission(self, plan, slot, permit):
        assert self.lock.locked()
        return plan == self.plan and permit == self.authority.permit

    def confirm_claim(self, plan, slot, fingerprint):
        assert self.lock.locked()
        claim = json.loads((self.directory / (slot + ".claim")).read_bytes())
        return plan == self.plan and api.digest(claim) == fingerprint

    def launch(self, plan, cases):
        assert self.lock.locked()
        self.calls.append(cases[0] if len(cases) == 1 else "batch")
        done = Future()
        done.set_result(None)
        return done

    def run(self, plan, dispatch):
        self.late = dispatch
        for case, _ in plan.cases:
            dispatch((case,))
        return self.result

    def seal(self, plan, completion):
        assert self.completion is None
        self.completion = completion
        return True

    def sealed(self, plan, completion):
        return self.completion == completion

    def verify(self, plan, result):
        self.checks.append(result)
        return self.verify_ok and result == self.result


@pytest.fixture
def host(tmp_path):
    return FixtureHost(tmp_path)


def test_inspection_claim_and_separate_handoff(host):
    assert operation(host.plan, host) == "eligible"
    assert not list(host.store().iterdir())
    assert operation(host.plan, host, execute=True) == "accepted"
    claim = json.loads(next(host.store().glob("*.claim")).read_bytes())
    assert claim["retryCharge"] == 0 and claim["attempts"] == 3
    assert claim["acceptanceUsed"] == 1 and claim["parent"] == fingerprint(host.raw)
    assert operation(host.plan, host, completed=host.result) == "verified-for-handoff"
    with pytest.raises(api.Held):
        host.late((host.plan.cases[0][0],))
    assert len(host.calls) == 3
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    host.authority = replace(host.authority, withdrawn=True)
    with pytest.raises(api.Held):
        operation(host.plan, host, completed=host.result)


@pytest.mark.parametrize("key,value", [
    ("exclusive", False), ("withdrawn", True), ("withdrawn", None), ("unmerged", False),
    ("retries_left", 1), ("retries_left", False), ("distinct_operation", False),
    ("verified_cases", ()), ("parent_bytes", b"{}"), ("permit", ""), ("approved_plan", "x"),
])
def test_missing_authority_never_spends(host, key, value):
    host.authority = replace(host.authority, **{key: value})
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert not host.calls and not list(host.store().iterdir())


@pytest.mark.parametrize("change", [
    {"corrected_source": api.digest("before")}, {"budget": 0}, {"budget": True},
    {"previously_used": 1}, {"expires": 1}, {"deadline": 1}, {"attempts": 2},
    {"cases": ()}, {"scan": ""}, {"limits": ""}, {"cleanup": ""}, {"review": ""},
])
def test_ineligible_even_with_matching_decision(host, change):
    candidate = replace(host.plan, **change)
    host.authority = replace(host.authority, approved_plan=candidate.identity(),
                             verified_cases=candidate.cases)
    with pytest.raises(api.Held):
        operation(candidate, host, execute=True)
    assert not host.calls and not list(host.store().iterdir())


def test_no_inheritance_between_plans(host):
    for field in ("history", "withdrawals", "lease", "verifier", "scan", "corrected_source"):
        with pytest.raises(api.Held):
            operation(replace(host.plan, **{field: api.digest("changed")}), host, execute=True)
    assert not list(host.store().iterdir())


def test_withdrawal_blocks_following_submissions_even_if_runner_catches(host):
    def run(plan, dispatch):
        dispatch((plan.cases[0][0],))
        with host.lock:
            host.authority = replace(host.authority, withdrawn=True)
        with pytest.raises(api.Held):
            dispatch((plan.cases[1][0],))
        return host.result
    host.run = run
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert host.calls == [host.plan.cases[0][0]]
    assert len(list(host.store().glob("*.claim"))) == 1
    assert not list(host.store().glob("*.result"))


def test_simultaneous_claims_and_changed_plan_share_a_slot(host):
    def attempt(_):
        try:
            return operation(host.plan, host, execute=True)
        except api.Held:
            return "held"
    with ThreadPoolExecutor(max_workers=4) as pool:
        assert sorted(pool.map(attempt, range(4))) == ["accepted", "held", "held", "held"]
    other = replace(host.plan, corrected_source=api.digest("next"))
    host.authority = replace(host.authority, approved_plan=other.identity(), permit=api.digest("new"))
    with pytest.raises(api.Held):
        operation(other, host, execute=True)
    assert len(host.calls) == 3


@pytest.mark.parametrize("failure", ["crash", "timeout", "partial", "duplicate", "unverified"])
def test_failure_spends_once_without_continuation(host, failure, monkeypatch):
    if failure == "crash":
        def stop(*args):
            raise KeyboardInterrupt
        host.run = stop
    elif failure == "timeout":
        def timeout(plan, dispatch):
            monkeypatch.setattr(api.time, "time", lambda: plan.expires)
            dispatch((plan.cases[0][0],))
            return host.result
        host.run = timeout
    elif failure == "partial":
        host.result = replace(host.result, passed=host.result.passed[:-1])
    elif failure == "duplicate":
        host.result = replace(host.result, passed=host.result.passed[:1] * 3)
    else:
        host.verify_ok = False
    with pytest.raises(KeyboardInterrupt if failure == "crash" else api.Held):
        operation(host.plan, host, execute=True)
    assert len(list(host.store().glob("*.claim"))) == 1
    monkeypatch.undo()
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    with pytest.raises(api.Held):
        operation(host.plan, host, completed=host.result)


def test_cli_has_no_unreviewed_adapter_or_caller_supplied_override(host, monkeypatch, capsys):
    for args in (["assess"], ["inspect"], ["execute"], ["verify"], ["execute", "--force"]):
        with pytest.raises(SystemExit) as held:
            wave_deliver.cmd_linked_acceptance(host.store(), args)
        assert held.value.code == 2
    assert not list(host.store().iterdir())
    capsys.readouterr()
    binding = api.Binding(host.plan.policy, lambda root, mode: (
        host.plan, host, host.result if mode == "verify" else None))
    monkeypatch.setattr(api, "RELEASE", binding)
    for mode, expected in (("inspect", "eligible"), ("execute", "accepted"),
                           ("verify", "verified-for-handoff")):
        with pytest.raises(SystemExit) as completed:
            wave_deliver.cmd_linked_acceptance(host.store(), [mode])
        assert completed.value.code == 0
        assert json.loads(capsys.readouterr().out)["linkedAcceptance"] == expected


def test_structure_precedes_source_selection_without_a_permit(host):
    scope = api.Scope(**{k: getattr(host.plan, k) for k in api.Scope.__annotations__})
    host.authority = replace(host.authority, permit="", designation="", approved_plan=scope.identity(), verified_cases=())
    assert operation(scope, host) == "eligible-for-preparation"
    with pytest.raises(api.Held):
        operation(scope, host, execute=True)
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert not host.calls and not list(host.store().iterdir())


@pytest.mark.parametrize("mode", ["missing", "unsupported", "reused", "caught", "batch"])
def test_submission_roster_is_exact_and_a_shared_batch_is_one_claim(host, mode):
    def run(plan, dispatch):
        keys = tuple(key for key, _ in plan.cases)
        if mode == "unsupported":
            dispatch((api.digest("other"),))
        if mode == "caught":
            with pytest.raises(api.Held):
                dispatch(())
        if mode == "reused":
            dispatch(keys)
        if mode != "missing":
            dispatch(keys)
        return host.result
    host.run = run
    if mode == "batch":
        assert operation(host.plan, host, execute=True) == "accepted"
        assert host.calls == ["batch"]
    else:
        with pytest.raises(api.Held):
            operation(host.plan, host, execute=True)
        assert host.calls == (["batch"] if mode == "reused" else [])


@pytest.mark.parametrize("change", [
    {"verdict": "running"}, {"budgetHalt": False}, {"nextAction": "resume"},
    {"mergeQueue": ["pending"]}, {"phases": {"5": {"status": "blocked", "mergeCommit": "abc"}}},
])
def test_parent_is_checked_even_with_a_consistent_digest(host, change):
    raw = json.dumps({**json.loads(host.raw), **change}).encode()
    plan = replace(host.plan, parent=fingerprint(raw))
    host.authority = replace(host.authority, approved_plan=plan.identity(), parent_bytes=raw)
    with pytest.raises(api.Held):
        operation(plan, host, execute=True)
    assert not list(host.store().iterdir())

def test_readiness_does_not_grant_execution(host):
    host.authority = replace(host.authority, permit="", designation="")
    assert operation(host.plan, host) == "eligible"
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert not host.calls and not list(host.store().iterdir())


@pytest.mark.parametrize("stage", [1, 2, 3, 4, "seal"])
def test_incomplete_publication_never_qualifies(host, monkeypatch, stage):
    original = api.os.fsync
    calls = []

    def fail_once(fd):
        calls.append(fd)
        if len(calls) == stage:
            raise OSError
        original(fd)

    if stage == "seal":
        host.seal = lambda *_: False
    else:
        monkeypatch.setattr(api.os, "fsync", fail_once)
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert host.completion is None
    with pytest.raises(api.Held):
        operation(host.plan, host, completed=host.result)
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)


def test_failure_publication_serializes_with_withdrawal(host, monkeypatch):
    claimed = threading.Event()
    withdrawing = threading.Event()
    returned = threading.Event()
    writes = []
    write = api._record

    def tracked(directory, name, payload):
        if name.endswith(".result"):
            writes.append((host.lock.locked(), payload["status"]))
        write(directory, name, payload)

    def withdraw():
        assert claimed.wait(5)
        with host.lock:
            host.authority = replace(host.authority, withdrawn=True)
            withdrawing.set()
            assert returned.wait(5)

    def fail(plan, dispatch):
        claimed.set()
        assert withdrawing.wait(5)
        returned.set()
        raise RuntimeError

    monkeypatch.setattr(api, "_record", tracked)
    host.run = fail
    with ThreadPoolExecutor(max_workers=1) as pool:
        writer = pool.submit(withdraw)
        with pytest.raises(api.Held):
            operation(host.plan, host, execute=True)
        writer.result()
    assert not writes
    assert len(list(host.store().glob("*.claim"))) == 1
    assert not host.calls

def test_runner_failure_records_under_current_guard(host, monkeypatch):
    write = api._record
    locked = []

    def tracked(directory, name, payload):
        locked.append(host.lock.locked())
        write(directory, name, payload)

    monkeypatch.setattr(api, "_record", tracked)
    host.verify_ok = False
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert locked == [True, True]
    assert json.loads(next(host.store().glob("*.result")).read_bytes())["status"] == "incomplete"


def test_bundled_dispatch_reaches_the_release_gate(repo_root, tmp_path):
    import subprocess
    import sys
    from build_zipapp import build_archive

    archive = build_archive(repo_root, tmp_path / "plugin")
    assert archive["verdict"] == "pass"
    for verb in ("assess", "inspect", "execute", "verify"):
        completed = subprocess.run(
            [sys.executable, str(archive["versionedPath"]), "wave", "linked-acceptance", verb],
            cwd=repo_root, capture_output=True, text=True, timeout=30,
        )
        assert completed.returncode == 2
        assert json.loads(completed.stdout) == {
            "verdict": "fail", "error": "linked acceptance unavailable or held"
        }


def test_wait_for_submitted_work_does_not_block_withdrawal(host):
    launched = threading.Event()
    cancelled = threading.Event()

    def pending():
        assert launched.wait(5)
        assert cancelled.wait(5)

    def withdraw():
        assert launched.wait(5)
        with host.lock:
            host.authority = replace(host.authority, withdrawn=True)
            cancelled.set()

    def run(plan, dispatch):
        first, second = (row[0] for row in plan.cases[:2])

        def submit(plan, cases):
            assert host.lock.locked()
            host.calls.append(first)
            launched.set()
            return work

        with ThreadPoolExecutor(max_workers=2) as pool:
            work = pool.submit(pending)
            writer = pool.submit(withdraw)
            host.launch = submit
            ticket = dispatch((first,))
            ticket.result(timeout=6)
            writer.result(timeout=6)
        with pytest.raises(api.Held):
            dispatch((second,))
        return host.result

    host.run = run
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert cancelled.is_set() and host.calls == [host.plan.cases[0][0]]
    assert not list(host.store().glob("*.result"))


def test_slow_seal_readback_holds_operation(host, monkeypatch):
    readback = host.sealed

    def delayed(plan, completion):
        monkeypatch.setattr(api.time, "time", lambda: plan.expires)
        return readback(plan, completion)

    host.sealed = delayed
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    with pytest.raises(api.Held):
        operation(host.plan, host, completed=host.result)
    assert len(list(host.store().glob("*.claim"))) == 1

@pytest.mark.parametrize("kind", ["pending", "cancelled", "exception", "invalid"])
def test_launch_requires_settled_tickets(host, kind):
    def launch(plan, cases):
        ticket = Future()
        if kind == "cancelled":
            ticket.cancel()
        if kind == "exception":
            ticket.set_exception(RuntimeError())
        return None if kind == "invalid" else ticket

    host.launch = launch
    with pytest.raises(api.Held):
        operation(host.plan, host, execute=True)
    assert host.completion is None
