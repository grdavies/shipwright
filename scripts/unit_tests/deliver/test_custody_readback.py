from dataclasses import replace
import pytest
import mac_linked_writer as mac
import wave_linked_acceptance as native
from .test_mac_linked_writer import components

@pytest.mark.parametrize("fresh", [False, True])
@pytest.mark.parametrize("loss", ["none","spent","other-plan","claim","other-claim","progress","generation","history"])
def test_readback_after_success(components,fresh,loss):
    driver,custody,_,host=components
    assert host.invoke("execute", driver.plan)=="accepted"
    if fresh:
        host=mac.MacWriterHost(driver,custody,custody.writer,custody.challenge,admitted_by_os=lambda:True)
    if loss=="spent":
        custody.spent=None
    elif loss=="other-plan":
        custody.spent=replace(custody.spent,plan=native.digest("other-plan"))
    elif loss in ("claim","other-claim"):
        custody.claim_override=True
        custody.claim=None if loss=="claim" else native.digest("other-claim")
    elif loss in ("history","generation"):
        setattr(custody, loss, native.digest("other"))
    elif loss=="progress":
        custody.progress_override=native.digest("other-progress")
    before=(list(driver.calls), list(custody.trace),custody.spent,custody.cleanups)
    if loss=="none":
        assert host.invoke("verify",driver.plan,driver.result)=="verified-for-handoff"
    else:
        with pytest.raises(native.Held):
            host.invoke("verify",driver.plan,driver.result)
    assert before==(list(driver.calls),list(custody.trace),custody.spent,custody.cleanups)

@pytest.mark.parametrize("fresh", [False, True])
def test_cleanup_after_seal_is_terminal(components, fresh):
    driver, custody, _, host = components
    sealed = driver.sealed

    def interrupt(plan, completion):
        result = sealed(plan, completion)
        custody.withdrawn = True
        return result

    driver.sealed = interrupt
    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert custody.cleanups == 1
    driver.sealed = sealed
    custody.withdrawn = False
    if fresh:
        host = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                                 admitted_by_os=lambda: True)
    with pytest.raises(native.Held):
        host.invoke("verify", driver.plan, driver.result)


@pytest.mark.parametrize("verb", ["assess", "inspect"])
@pytest.mark.parametrize("state", ["unused", "unauthorized", "reserved", "uncertain", "spent", "claimed"])
def test_readonly_eligibility_observes_independent_slot_without_consuming(components, verb, state):
    driver, custody, _, _ = components
    plan = driver.plan
    if verb == "assess":
        plan = native.Scope(**{name: getattr(plan, name) for name in native.Scope.__annotations__})
        driver.authority = replace(driver.authority, approved_plan=plan.identity(),
                                   permit="", designation="", verified_cases=())
    if state == "unauthorized":
        custody.authorized_unused = False
    if state in ("reserved", "uncertain"):
        custody.reservation_override = state
    if state == "spent":
        custody.spent = custody.confirmation
    if state == "claimed":
        custody.claim_override = True
        custody.claim = native.digest("claim-without-local-entry")
    fresh = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                             admitted_by_os=lambda: True)
    before = (custody.reserved, custody.spent, list(custody.trace))
    if state == "unused":
        assert fresh.invoke(verb, plan) == ("eligible" if verb == "inspect" else "eligible-for-preparation")
    else:
        with pytest.raises(native.Held, match="unused-slot-unconfirmed"):
            fresh.invoke(verb, plan)
    assert before == (custody.reserved, custody.spent, custody.trace)
    assert not list(driver.store().iterdir()) and not driver.calls


@pytest.mark.parametrize("boundary", ["verify", "seal", "sealed", "finalize-unknown", "finalize-raises"])
def test_interruption_after_driver_return_cannot_be_converted_to_success(components, boundary):
    driver, custody, _, host = components
    if boundary in ("verify", "seal", "sealed"):
        original = getattr(driver, boundary)

        def interrupt(*args):
            result = original(*args)
            custody.progress_override = native.digest("changed-continuity")
            return result

        setattr(driver, boundary, interrupt)
    elif boundary == "finalize-unknown":
        custody.finalize_result = None
    else:
        def interrupt_finalization():
            raise InterruptedError("fixture stopped")
        custody.finalize_fault = interrupt_finalization

    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert custody.terminal and custody.cleanups == 1
    if boundary in ("verify", "seal", "sealed"):
        setattr(driver, boundary, original)
    custody.progress_override = None
    for candidate in (host, mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                                             admitted_by_os=lambda: True)):
        with pytest.raises(native.Held):
            candidate.invoke("verify", driver.plan, driver.result)
    assert custody.cleanups == 1


@pytest.mark.parametrize("loss", ["time", "cutoff", "completion", "affirmative-record"])
def test_final_handoff_binds_time_completion_and_affirmative_record(components, loss):
    driver, custody, _, host = components
    assert host.invoke("execute", driver.plan) == "accepted"
    if loss == "time":
        custody.now = None
    elif loss == "cutoff":
        custody.now = custody.confirmation.cutoff
    elif loss == "completion":
        custody.handoff = replace(custody.handoff, completion=native.digest("other-completion"))
    else:
        custody.handoff = None
    fresh = mac.MacWriterHost(driver, custody, custody.writer, custody.challenge,
                             admitted_by_os=lambda: True)
    with pytest.raises(native.Held):
        fresh.invoke("verify", driver.plan, driver.result)
    assert custody.cleanups == 0


def test_verify_rechecks_after_driver_returns_and_does_not_consume(components):
    driver, custody, _, host = components
    assert host.invoke("execute", driver.plan) == "accepted"
    verify = driver.verify

    def mark_progress_lost(*args):
        verified = verify(*args)
        custody.progress_override = native.digest("lost-after-verifier")
        return verified

    driver.verify = mark_progress_lost
    with pytest.raises(native.Held):
        host.invoke("verify", driver.plan, driver.result)
    assert custody.cleanups == 0 and not custody.terminal



def test_swift_and_python_bridge_have_exact_verb_result_parity():
    from pathlib import Path
    import re
    from mac_linked_writer_bridge import _OUTCOMES

    root = Path(__file__).resolve().parents[2]
    implementation = (root / "MacLinkedCaller.swift").read_text()
    table = implementation.split("let expected = [", 1)[1].split("]", 1)[0]
    swift = re.findall(r'"([a-z]+)"\s*:\s*"([a-z-]+)"', table)
    assert len(swift) == len(_OUTCOMES) == 4
    assert dict(swift) == _OUTCOMES
    suite = (Path(__file__).with_name("MacLinkedCallerInputTests.swift")).read_text()
    suite_table = suite.split("let outcomes = [", 1)[1].split("]", 1)[0]
    checked = re.findall(r'\("([a-z]+)",\s*"([a-z-]+)"\)', suite_table)
    assert len(checked) == 4 and dict(checked) == _OUTCOMES


def test_fresh_enrolled_reader_does_not_inherit_permit(components):
    driver, custody, _, host = components
    assert host.invoke("execute", driver.plan) == "accepted"
    original = custody.handoff
    custody.writer = native.digest("fixture-fresh-enrolled-writer")
    fresh = mac.MacWriterHost(driver, custody, custody.writer, native.digest("new-challenge"),
                              admitted_by_os=lambda: True)
    assert fresh.invoke("verify", driver.plan, driver.result) == "verified-for-handoff"
    with pytest.raises(native.Held):
        fresh.invoke("execute", driver.plan)
    assert custody.handoff == original and custody.cleanups == 0


def test_custody_claim_cannot_differ_from_claim_committed_by_native_result(components):
    driver, custody, _, host = components
    assert host.invoke("execute", driver.plan) == "accepted"
    different = native.digest("unrelated-claim")
    custody.claim_override = True
    custody.claim = different
    custody.handoff = replace(custody.handoff, claim=different)
    with pytest.raises(native.Held, match="handoff-held"):
        host.invoke("verify", driver.plan, driver.result)
    assert custody.cleanups == 0


def test_original_writer_stays_terminal_even_if_stop_ack_is_lost(components):
    driver, custody, _, host = components
    custody.finalize_result = None
    stop = custody.stop_handoff

    def uncertain_stop(plan):
        stop(plan)
        return None

    custody.stop_handoff = uncertain_stop
    with pytest.raises(native.Held, match="cleanup-unconfirmed"):
        host.invoke("execute", driver.plan)
    assert custody.terminal and custody.cleanups == 1
    custody.read_handoff = lambda _: pytest.fail("terminal writer must not request readback")
    with pytest.raises(native.Held, match="handoff-held"):
        host.invoke("verify", driver.plan, driver.result)
