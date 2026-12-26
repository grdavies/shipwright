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
