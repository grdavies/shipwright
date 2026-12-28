"""Disposable authority test doubles; they never implement OS admission in production."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import replace
from threading import Event, Lock
import json
import time

import pytest

import mac_linked_writer as mac
import wave_linked_acceptance as native
from .test_linked_acceptance import FixtureHost


class ProtectedFixture:
    def __init__(self, driver):
        self.driver = driver
        self.gate = Lock()
        self.writer, self.challenge, self.generation, self.history = (
            native.digest(x) for x in ("fixture-writer", "fixture-challenge", "fixture-generation", "fixture-history")
        )
        self.now = int(time.time())
        self.progress = native.digest("fixture-progress")
        self.progress_override = None
        self.claim = None
        self.claim_override = False
        self.spent = None
        self.reserved = False
        self.authorized_unused = True
        self.reservation_override = None
        self.reserve_result = True
        self.withdrawn = False
        self.cleanups = 0
        self.cleanup_result = True
        self.trace = []
        self.spend_fault = None
        self.handoff = None
        self.terminal = False
        self.finalize_result = True
        self.finalize_fault = None
        plan = driver.plan
        self.slot = native.digest([plan.repository, plan.run, plan.phase])
        self.confirmation = mac.Confirmation(
            self.slot, plan.identity(), driver.authority.designation,
            driver.authority.permit, self.challenge, self.writer,
            self.now - 1, plan.expires - 1,
        )

    @contextmanager
    def guard(self):
        with self.gate:
            yield

    def observe(self, plan):
        assert self.gate.locked()
        claim = self.driver.store() / (self.slot + ".claim")
        readback = None if not claim.is_file() else native.digest(json.loads(claim.read_bytes()))
        if self.claim_override:
            readback = self.claim
        return mac.Observation(self.generation, self.history,
                               self.progress_override or self.progress, self.writer, self.now,
                               self.withdrawn, self.authorized_unused,
                               self.reservation_override or ("reserved" if self.reserved else "absent"),
                               self.spent, readback)

    def expected_progress(self, plan):
        assert self.gate.locked()
        return self.progress

    def reserve_confirmation(self, plan, slot, writer, challenge):
        assert self.gate.locked()
        assert (slot, writer, challenge) == (self.slot, self.writer, self.challenge)
        if self.reserved:
            return False
        self.reserved = True
        return self.reserve_result

    def read_confirmation(self, plan):
        assert self.gate.locked() and self.reserved
        return self.confirmation

    def spend(self, plan, exact):
        assert self.gate.locked()
        assert exact == self.confirmation
        assert self.spent is None
        assert not (self.driver.store() / (self.slot + ".claim")).exists()
        self.trace.append("confirmation-consumed")
        self.spent = exact
        if self.spend_fault:
            self.spend_fault()
        return True

    def record_handoff(self, plan, exact):
        assert self.gate.locked()
        assert self.handoff is None and not self.terminal
        assert self.driver.completion == exact.completion
        self.handoff = exact
        if self.finalize_fault:
            self.finalize_fault()
        return self.finalize_result

    def read_handoff(self, plan):
        assert self.gate.locked()
        return None if self.terminal else self.handoff

    def stop_handoff(self, plan):
        assert self.gate.locked()
        self.terminal = True
        return True

    def cancel_and_reconcile(self, plan):
        with self.gate:
            assert self.terminal
            self.cleanups += 1
            self.trace.append("cleanup")
            return self.cleanup_result


@pytest.fixture
def components(tmp_path):
    driver = FixtureHost(tmp_path)
    custody = ProtectedFixture(driver)
    admitted = [True]
    host = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                             admitted_by_os=lambda: admitted[0])
    return driver, custody, admitted, host


def test_exact_join_before_first_submission_and_separate_verify(components):
    driver, custody, _, host = components
    launcher = driver.launch

    def launch(plan, cases):
        assert custody.gate.locked()
        assert custody.spent == custody.confirmation
        claim = json.loads((driver.store() / (custody.slot + ".claim")).read_bytes())
        custody.trace.append("claim-read")
        assert claim["acceptanceUsed"] == 1 and claim["retryCharge"] == 0
        assert claim["attempts"] == plan.attempts
        return launcher(plan, cases)

    driver.launch = launch
    assert host.invoke("inspect", driver.plan) == "eligible"
    assert custody.spent is None and not list(driver.store().iterdir())
    assert host.invoke("execute", driver.plan) == "accepted"
    assert custody.trace == ["confirmation-consumed", "claim-read", "claim-read", "claim-read"]
    assert host.invoke("verify", driver.plan, driver.result) == "verified-for-handoff"
    with pytest.raises(native.Held, match="session-held"):
        host.invoke("execute", driver.plan)
    assert custody.cleanups == 0


@pytest.mark.parametrize("invalid", [False, None, 1, "authenticated"])
def test_untrusted_os_admission_never_enters_driver(components, invalid):
    driver, custody, admitted, host = components
    admitted[0] = invalid
    with pytest.raises(native.Held, match="writer-unavailable"):
        host.invoke("execute", driver.plan)
    assert not list(driver.store().iterdir()) and custody.spent is None


@pytest.mark.parametrize("field", ["slot", "plan", "designation", "permit", "writer", "challenge",
                                    "not_before", "cutoff"])
def test_exact_live_confirmation_fields(components, field):
    driver, custody, _, host = components
    invalid = custody.now + 300 if field in ("not_before", "cutoff") else native.digest("other")
    custody.confirmation = replace(custody.confirmation, **{field: invalid})
    with pytest.raises(native.Held, match="confirmation-held"):
        host.invoke("execute", driver.plan)
    assert custody.spent is None and not list(driver.store().iterdir())


@pytest.mark.parametrize("fault", ["missing", "pending", "already-consumed", "stale-writer"])
def test_ineligible_confirmation_or_custody(components, fault):
    driver, custody, _, host = components
    if fault == "missing":
        custody.confirmation = None
    if fault == "pending":
        custody.withdrawn = True
    if fault == "already-consumed":
        custody.spent = custody.confirmation
    if fault == "stale-writer":
        custody.writer = native.digest("later-writer")
    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert not list(driver.store().iterdir()) and not driver.calls


def test_unverified_readback_never_enters_runner(components):
    driver, custody, _, host = components
    custody.claim_override = True
    driver.run = lambda *_: pytest.fail("runner entered before claim readback")
    with pytest.raises(native.Held, match="claim-readback-held"):
        host.invoke("execute", driver.plan)
    assert len(list(driver.store().glob("*.claim"))) == 1
    assert not custody.claim and not list(driver.store().glob("*.result"))
    assert custody.cleanups == 1


@pytest.mark.parametrize("loss", ["withdrawal", "generation", "history", "os", "time", "claim", "spent", "progress"])
def test_loss_after_first_submission_closes_gate_and_cleans_up(components, loss):
    driver, custody, admitted, host = components
    launch = driver.launch

    def launch_then_lose(plan, cases):
        ticket = launch(plan, cases)
        if loss == "withdrawal":
            custody.withdrawn = True
        if loss in ("generation", "history"):
            setattr(custody, loss, native.digest("changed"))
        if loss == "os":
            admitted[0] = False
        if loss == "time":
            custody.now -= 1
        if loss == "claim":
            custody.claim_override = True
        if loss == "spent":
            custody.spent = None
        if loss == "progress":
            custody.progress_override = native.digest("missing intent")
        return ticket

    driver.launch = launch_then_lose
    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert len(driver.calls) == custody.cleanups == 1
    assert len(list(driver.store().glob("*.claim"))) == 1
    assert not list(driver.store().glob("*.result"))


def test_uncertain_spend_never_rearms_in_same_or_fresh_instance(components):
    driver, custody, _, host = components

    def interrupted():
        raise OSError("fixture write completion unknown")

    custody.spend_fault = interrupted
    with pytest.raises(native.Held, match="writer-operation-held"):
        host.invoke("execute", driver.plan)
    assert custody.spent and custody.cleanups == 1
    assert not list(driver.store().iterdir())
    with pytest.raises(native.Held, match="session-held"):
        host.invoke("execute", driver.plan)
    fresh = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                              admitted_by_os=lambda: True)
    with pytest.raises(native.Held, match="confirmation-held"):
        fresh.invoke("execute", driver.plan)
    assert custody.cleanups == 1 and not driver.calls


def test_cleanup_uncertainty_preserves_claim_and_refuses_success(components):
    driver, custody, _, host = components
    custody.claim_override = True
    custody.cleanup_result = 1
    with pytest.raises(native.Held, match="cleanup-unconfirmed"):
        host.invoke("execute", driver.plan)
    assert custody.cleanups == 1 and len(list(driver.store().glob("*.claim"))) == 1


def test_no_parent_scope_mutation_or_early_reservation(components):
    driver, custody, _, host = components
    scope = native.Scope(**{key: getattr(driver.plan, key) for key in native.Scope.__annotations__})
    original = driver.authority
    driver.authority = replace(original, approved_plan=scope.identity(), permit="", designation="",
                               verified_cases=())
    assert host.invoke("assess", scope) == "eligible-for-preparation"
    with pytest.raises(native.Held, match="invalid-command"):
        host.invoke("execute", scope)
    assert driver.authority.parent_bytes == original.parent_bytes
    assert not list(driver.store().iterdir()) and custody.spent is None


def test_second_invocation_cannot_queue_or_steal_active_session(components):
    driver, custody, _, host = components
    entered, resume = Event(), Event()
    run = driver.run

    def wait_for_test(plan, dispatch):
        entered.set()
        assert resume.wait(5)
        return run(plan, dispatch)

    driver.run = wait_for_test
    with ThreadPoolExecutor(1) as pool:
        first = pool.submit(host.invoke, "execute", driver.plan)
        assert entered.wait(5)
        try:
            with pytest.raises(native.Held, match="writer-busy"):
                host.invoke("execute", driver.plan)
        finally:
            resume.set()
        assert first.result(timeout=5) == "accepted"
    assert custody.cleanups == 0 and custody.trace.count("confirmation-consumed") == 1


def test_no_operational_binding_or_repository_selected_provider():
    assert native.RELEASE is None


def test_changed_writer_process_refuses_before_os_callback(components, monkeypatch):
    driver, custody, _, host = components
    owner_pid = mac.os.getpid()
    monkeypatch.setattr(mac.os, "getpid", lambda: owner_pid + 1)
    with pytest.raises(native.Held, match="writer-unavailable"):
        host.invoke("execute", driver.plan)
    assert custody.spent is None and not list(driver.store().iterdir())


def test_lost_os_admission_during_owner_consumption_keeps_spent_hold(components):
    driver, custody, admitted, host = components
    custody.spend_fault = lambda: admitted.__setitem__(0, False)
    with pytest.raises(native.Held, match="writer-unavailable"):
        host.invoke("execute", driver.plan)
    assert custody.spent is not None and custody.cleanups == 1
    assert not driver.calls and not list(driver.store().iterdir())


def test_late_withdrawal_after_seal_prevents_handoff(components):
    driver, custody, _, host = components
    sealed = driver.sealed

    def withdraw_after_seal_read(plan, completion):
        result = sealed(plan, completion)
        custody.withdrawn = True
        return result

    driver.sealed = withdraw_after_seal_read
    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert custody.cleanups == 1
    assert len(list(driver.store().glob("*.claim"))) == 1
    with pytest.raises(native.Held, match="handoff-held"):
        host.invoke("verify", driver.plan, driver.result)


@pytest.mark.parametrize("loss", ["confirmation", "history", "progress", "missing-time", "withdrawal"])
def test_uncertain_pre_spend_never_reuses_same_confirmation(components, loss):
    driver, custody, _, host = components
    clean = (custody.confirmation, custody.history, custody.progress_override,
             custody.now, custody.withdrawn)
    original_read = custody.read_confirmation

    def disturb_at_consume(plan):
        if custody.reserved:
            if loss == "confirmation":
                custody.confirmation = None
            if loss == "history":
                custody.history = native.digest("changed-pre-spend-history")
            if loss == "progress":
                custody.progress_override = native.digest("changed-pre-spend-progress")
            if loss == "missing-time":
                custody.now = None
            if loss == "withdrawal":
                custody.withdrawn = True
        return original_read(plan)

    custody.read_confirmation = disturb_at_consume
    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert custody.spent is None
    assert not driver.calls and not list(driver.store().iterdir())
    (custody.confirmation, custody.history, custody.progress_override,
     custody.now, custody.withdrawn) = clean
    custody.read_confirmation = original_read
    with pytest.raises(native.Held, match="session-held"):
        host.invoke("execute", driver.plan)
    fresh = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                              admitted_by_os=lambda: True)
    with pytest.raises(native.Held, match="confirmation-reservation-held"):
        fresh.invoke("execute", driver.plan)
    assert not driver.calls and not list(driver.store().iterdir())


def test_nonempty_spend_return_never_reaches_native_claim(components):
    driver, custody, _, host = components
    persist = custody.spend

    def ambiguous(plan, exact):
        persist(plan, exact)
        return "uncertain"

    custody.spend = ambiguous
    with pytest.raises(native.Held, match="spend-unconfirmed"):
        host.invoke("execute", driver.plan)
    assert custody.spent is not None
    assert not list(driver.store().iterdir()) and not driver.calls
    fresh = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                              admitted_by_os=lambda: True)
    with pytest.raises(native.Held, match="confirmation-held"):
        fresh.invoke("execute", driver.plan)


@pytest.mark.parametrize("answer", [False, None, 1, "unknown"])
def test_ambiguous_reservation_never_reads_response_or_claims(components, answer):
    driver, custody, _, host = components
    custody.reserve_result = answer
    custody.read_confirmation = lambda _: pytest.fail("unconfirmed reservation read")
    with pytest.raises(native.Held, match="confirmation-reservation-held"):
        host.invoke("execute", driver.plan)
    assert custody.spent is None and not list(driver.store().iterdir())
    fresh = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                              admitted_by_os=lambda: True)
    with pytest.raises(native.Held, match="confirmation-reservation-held"):
        fresh.invoke("execute", driver.plan)
    assert not driver.calls


def test_bridge_os_denial_does_not_resolve_or_touch_custody(components):
    from mac_linked_writer_bridge import WriterBridge

    driver, custody, admitted, host = components
    admitted[0] = False
    bridge = WriterBridge(host, lambda _: pytest.fail("resolver entered"))
    assert bridge("execute") == "held"
    assert not custody.reserved and not list(driver.store().iterdir())


def test_bridge_does_not_retry_unknown_resolution(components):
    from mac_linked_writer_bridge import WriterBridge, WriterRequest

    driver, custody, _, host = components
    requests = []

    def resolve(verb):
        requests.append(verb)
        if len(requests) == 1:
            raise OSError("invented private diagnostics")
        return WriterRequest(driver.plan)

    bridge = WriterBridge(host, resolve)
    assert bridge("execute and retry") == "held"
    assert bridge("execute") == bridge("execute") == "held"
    assert requests == ["execute"] and not custody.reserved
    assert not list(driver.store().iterdir())


def test_bridge_joins_readonly_execute_and_separate_verify(components):
    from mac_linked_writer_bridge import WriterBridge, WriterRequest

    driver, custody, _, host = components
    bridge = WriterBridge(host, lambda verb: WriterRequest(
        driver.plan, driver.result if verb == "verify" else None))
    assert bridge("inspect") == "eligible"
    assert not custody.reserved
    assert bridge("execute") == "accepted"
    assert bridge("verify") == "verified-for-handoff"
    assert bridge("execute") == "held"
    assert custody.spent and len(driver.calls) == len(driver.plan.cases)


@pytest.fixture
def installation(components, monkeypatch):
    import os
    from concurrent.futures import Future
    from types import SimpleNamespace

    import mac_linked_release as release
    from mac_linked_writer_bridge import WriterRequest

    driver, custody, admitted, _ = components
    plan = driver.plan
    trace = []
    options = SimpleNamespace(policy=plan.policy, intent=True, confirmation=True,
                              cutoff=plan.expires - 5, reply=True, teardown=True,
                              after_intent=None, future_fault=None)
    root = driver.store()
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)

    def resolve(verb):
        trace.append(verb)
        selected = native.Scope(**{k: getattr(plan, k) for k in native.Scope.__annotations__})
        return WriterRequest(selected if verb == "assess" else plan,
                             driver.result if verb == "verify" else None)

    def reserve(slot, writer, challenge):
        trace.append("reserve")
        return custody.reserve_confirmation(plan, slot, writer, challenge)

    def read(plan):
        assert (root / (custody.slot + ".confirmation")).is_file()
        trace.append("confirm")
        return custody.confirmation if options.confirmation else None

    def intent(plan, case):
        assert custody.gate.locked() and driver.lock.locked()
        assert (root / (custody.slot + ".claim")).exists()
        trace.append(("intent", case))
        if options.after_intent:
            options.after_intent()
        return options.intent

    def submit(plan, case):
        assert trace[-1] == ("intent", case)
        driver.launch(plan, (case,))
        future = Future()
        if options.future_fault == "timeout":
            class TimeoutTicket(Future):
                def result(self, timeout=None):
                    assert 0 < timeout <= 90 and not custody.gate.locked()
                    raise TimeoutError
            return TimeoutTicket()
        if options.future_fault == "interrupt":
            future.set_exception(KeyboardInterrupt())
        elif options.future_fault == "exception":
            future.set_exception(OSError("lost provider"))
        else:
            future.set_result(dict(driver.result.passed)[case] if options.reply else None)
        return future

    def teardown(plan):
        assert not custody.gate.locked() and not driver.lock.locked()
        trace.append("teardown")
        return driver.result.teardown if options.teardown else None

    custody.reserve_once = reserve
    custody.read_confirmation = read
    work = release.Workload(intent, submit, teardown, lambda plan: options.cutoff)
    try:
        bridge = release.enrolled_writer(
            policy=options.policy, directory_fd=fd, driver=driver, records=custody,
            work=work, writer=custody.writer, challenge=custody.challenge,
            admitted_by_os=lambda: admitted[0], resolve=resolve,
        )

        def fresh_reader():
            return release.enrolled_writer(
                policy=options.policy, directory_fd=fd, driver=driver, records=custody,
                work=work, writer=custody.writer, challenge=native.digest("reader session"),
                admitted_by_os=lambda: admitted[0], resolve=resolve,
            )

        options.fresh_reader = fresh_reader

        def connect(path, policy):
            assert path == root and policy == options.policy
            return bridge
        monkeypatch.setattr(native, "RELEASE", native.WriterBinding(plan.policy, connect))
        yield options, trace
    finally:
        os.close(fd)


def _command(driver, capsys, verb, expected=None):
    import wave_deliver

    with pytest.raises(SystemExit) as outcome:
        wave_deliver.cmd_linked_acceptance(driver.store(), [verb])
    captured = capsys.readouterr()
    assert outcome.value.code == (0 if expected else 2)
    if expected:
        assert json.loads(captured.out) == {"verdict": "pass", "linkedAcceptance": expected}
    else:
        assert "linked acceptance unavailable or held" in captured.out + captured.err


def test_release_verb_only_single_execution(installation, components, capsys):
    _, trace = installation
    driver, custody, _, _ = components
    original = driver.authority
    scope = native.Scope(**{k: getattr(driver.plan, k) for k in native.Scope.__annotations__})
    driver.authority = replace(original, approved_plan=scope.identity(), designation="",
                               permit="", verified_cases=())
    _command(driver, capsys, "assess", "eligible-for-preparation")
    driver.authority = original
    _command(driver, capsys, "inspect", "eligible")
    assert not list(driver.store().iterdir())
    _command(driver, capsys, "execute", "accepted")
    assert trace == ["assess", "inspect", "execute", "reserve", "confirm",
                     *(("intent", key) for key, _ in driver.plan.cases), "teardown"]
    before = {p: p.read_bytes() for p in driver.store().iterdir()}
    _command(driver, capsys, "verify", "verified-for-handoff")
    _command(driver, capsys, "execute")
    assert {p: p.read_bytes() for p in driver.store().iterdir()} == before
    assert driver.calls == [key for key, _ in driver.plan.cases]
    assert trace.count("execute") == 1 and custody.cleanups == 0


@pytest.mark.parametrize("fault", ["policy", "confirmation", "intent", "cutoff", "reply", "teardown"])
def test_enrolled_failure_stops_at_exact_stage(installation, components, capsys, fault):
    options, trace = installation
    driver, custody, _, _ = components
    setattr(options, fault, False)
    _command(driver, capsys, "execute")
    assert custody.handoff is None
    assert custody.reserved == (fault != "policy")
    assert custody.cleanups == int(fault not in ("policy", "confirmation"))
    assert len(driver.calls) == {"reply": 1, "teardown": 3}.get(fault, 0)
    assert trace.count("confirm") <= 1


@pytest.mark.parametrize("reply", [None, 1, "eligible", "accepted ", "held"])
def test_writer_reply_never_falls_back_to_direct_mode(components, monkeypatch, capsys, reply):
    driver, _, _, _ = components
    calls = []

    def connect(root, policy):
        def invoke(verb):
            calls.append(verb)
            return reply
        return invoke

    monkeypatch.setattr(native, "RELEASE", native.WriterBinding(driver.plan.policy, connect))
    _command(driver, capsys, "execute")
    assert calls == ["execute"] and not list(driver.store().iterdir())


def test_replaced_store_is_held_before_confirmation(installation, components, capsys):
    driver, custody, _, _ = components
    root = driver.store()
    moved = root.with_name(root.name + ".moved")
    root.rename(moved)
    try:
        root.mkdir(mode=0o700)
        _command(driver, capsys, "execute")
        assert not custody.reserved and not driver.calls
        assert not list(root.iterdir()) and not list(moved.iterdir())
    finally:
        root.rmdir()
        moved.rename(root)


@pytest.mark.parametrize("fault", ["withdrawn", "generation", "history", "progress", "claim",
                                   "time", "reservation", "spent", "writer", "admission",
                                   "exception", "timeout"])
def test_submission_failure_cannot_publish(installation, components, capsys, fault):
    options, _ = installation
    driver, custody, admitted, _ = components

    def disturb():
        if fault == "admission":
            admitted[0] = False
        elif fault == "withdrawn":
            custody.withdrawn = True
        elif fault == "claim":
            custody.claim_override = True
            custody.claim = native.digest("different")
        elif fault == "progress":
            custody.progress_override = native.digest("different")
        elif fault == "time":
            custody.now = options.cutoff
        elif fault == "reservation":
            custody.reservation_override = "absent"
        elif fault == "spent":
            custody.spent = None
        elif fault in ("timeout", "exception"):
            options.future_fault = fault
        else:
            setattr(custody, fault, native.digest("different"))

    options.after_intent = disturb
    _command(driver, capsys, "execute")
    assert custody.handoff is None and custody.cleanups == 1
    assert len(driver.calls) == int(fault in ("timeout", "exception"))
    assert custody.terminal
    _command(driver, capsys, "verify")
    assert custody.cleanups == 1


@pytest.mark.parametrize("fault", ["negative", "before", "after", "missing", "changed"])
def test_enrolled_publication_uncertainty_stays_terminal(installation, components, capsys, fault):
    driver, custody, _, _ = components
    record = custody.record_handoff

    def publish(plan, proof):
        if fault == "before":
            raise OSError("publication unavailable")
        record(plan, proof)
        if fault == "after":
            raise OSError("publication acknowledgement lost")
        if fault == "missing":
            custody.handoff = None
        if fault == "changed":
            custody.handoff = replace(proof, completion=native.digest("changed"))
        return fault != "negative"

    custody.record_handoff = publish
    _command(driver, capsys, "execute")
    assert custody.terminal and custody.cleanups == 1
    _command(driver, capsys, "verify")
    _command(driver, capsys, "execute")
    assert custody.cleanups == 1 and len(driver.calls) == 3


def test_enrolled_original_proof_is_read_only_for_new_session(installation, components, capsys):
    driver, custody, _, _ = components
    _command(driver, capsys, "execute", "accepted")
    original = custody.handoff
    custody.writer = native.digest("different reader")
    reader = mac.MacWriterHost(driver, custody, custody.writer, native.digest("new session"),
                               admitted_by_os=lambda: True)
    assert reader.invoke("verify", driver.plan, driver.result) == "verified-for-handoff"
    with pytest.raises(native.Held):
        reader.invoke("execute", driver.plan)
    assert custody.handoff == original and len(driver.calls) == 3


@pytest.mark.parametrize("field", ["writer", "challenge"])
def test_original_reservation_corroborates_spent_admission(installation, components, capsys, field):
    driver, custody, _, _ = components
    _command(driver, capsys, "execute", "accepted")
    custody.spent = replace(custody.spent, **{field: native.digest("unrelated session")})
    custody.handoff = replace(custody.handoff, admission=custody.spent)
    _command(driver, capsys, "verify")
    assert custody.cleanups == 0 and len(driver.calls) == 3


def test_expiry_during_post_intent_observation(installation, components, capsys, monkeypatch):
    from types import SimpleNamespace

    import mac_linked_release as release

    options, _ = installation
    driver, custody, _, _ = components
    clock = SimpleNamespace(time=time.time, monotonic=lambda: 1.0)
    monkeypatch.setattr(release, "time", clock)
    original = custody.expected_progress

    def delayed(plan):
        clock.monotonic = lambda: 201.0
        return original(plan)

    def after():
        custody.expected_progress = delayed

    options.after_intent = after
    _command(driver, capsys, "execute")
    assert not driver.calls and custody.terminal and custody.cleanups == 1


@pytest.mark.parametrize("fault", ["mode", "hard-link", "symlink"])
def test_fresh_reader_rejects_tampered_confirmation(installation, components, capsys, fault):
    import os

    options, _ = installation
    driver, custody, _, _ = components
    _command(driver, capsys, "execute", "accepted")
    custody.writer = native.digest("fresh reader")
    reader = options.fresh_reader()
    assert reader("verify") == "verified-for-handoff"
    marker = driver.store() / (custody.slot + ".confirmation")
    other = marker.with_suffix(".other")
    if fault == "mode":
        marker.chmod(0o640)
    elif fault == "hard-link":
        os.link(marker, other)
    else:
        marker.rename(other)
        marker.symlink_to(other)
    assert reader("verify") == "held"
    assert custody.cleanups == 0 and len(driver.calls) == 3


@pytest.mark.parametrize("lost_ack", [False, True])
def test_enrolled_interruption_stops_before_cleanup(installation, components, capsys, lost_ack):
    options, _ = installation
    driver, custody, _, _ = components
    options.future_fault = "interrupt"
    stop = custody.stop_handoff

    def interrupted_stop(plan):
        stop(plan)
        raise SystemExit

    if lost_ack:
        custody.stop_handoff = interrupted_stop
        _command(driver, capsys, "execute")
    else:
        with pytest.raises(KeyboardInterrupt):
            _command(driver, capsys, "execute")
    assert custody.terminal and custody.cleanups == 1 and custody.handoff is None
    assert len(driver.calls) == 1
    _command(driver, capsys, "verify")
