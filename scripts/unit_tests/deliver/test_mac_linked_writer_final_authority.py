from dataclasses import replace
import pytest
import wave_linked_acceptance as native
from .test_mac_linked_writer import components


@pytest.mark.parametrize("mode", ["execute", "verify"])
@pytest.mark.parametrize("change", [
    {"withdrawn": True}, {"exclusive": False}, {"verified_cases": ()},
    {"approved_plan": native.digest("different")}, {"parent_bytes": b"{}"},
    {"retries_left": 1}, {"unmerged": False}, {"distinct_operation": False},
])
def test_new_grant_after_native_success(components, mode, change, monkeypatch):
    driver, custody, _, host = components
    if mode == "verify":
        assert host.invoke("execute", driver.plan) == "accepted"
    original = native.linked_acceptance
    returned = []

    def transition(*args, **kwargs):
        result = original(*args, **kwargs)
        returned.append(result)
        driver.authority = replace(driver.authority, **change)
        return result

    writes = []
    publish = custody.record_handoff

    def capture(plan, receipt):
        writes.append(receipt)
        return publish(plan, receipt)

    monkeypatch.setattr(custody, "record_handoff", capture)
    monkeypatch.setattr(native, "linked_acceptance", transition)
    with pytest.raises(native.Held):
        host.invoke(mode, driver.plan, None if mode == "execute" else driver.result)
    assert returned == ["accepted" if mode == "execute" else "verified-for-handoff"]
    assert writes == []
    assert custody.cleanups == int(mode == "execute")


@pytest.mark.parametrize("state", ["unauthorized", "reserved", "uncertain"])
def test_execute_requires_independent_unused_authority_before_reserve(components, state, monkeypatch):
    driver, custody, _, host = components
    if state == "unauthorized":
        custody.authorized_unused = False
    else:
        custody.reservation_override = state
    monkeypatch.setattr(custody, "reserve_confirmation", lambda *_: pytest.fail("unexpected reserve"))
    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert not driver.calls and not list(driver.store().iterdir())


@pytest.mark.parametrize("state", ["absent", "uncertain", "lost-unused-authority"])
def test_recheck_reservation_before_reading_confirmation(components, state, monkeypatch):
    driver, custody, _, host = components
    reserve = custody.reserve_confirmation

    def transition(*args):
        result = reserve(*args)
        if state == "lost-unused-authority":
            custody.authorized_unused = False
        else:
            custody.reservation_override = state
        return result

    monkeypatch.setattr(custody, "reserve_confirmation", transition)
    monkeypatch.setattr(custody, "read_confirmation", lambda *_: pytest.fail("unexpected response read"))
    with pytest.raises(native.Held, match="confirmation-reservation-held"):
        host.invoke("execute", driver.plan)
    assert custody.spent is None and not list(driver.store().iterdir())


@pytest.mark.parametrize("state", ["absent", "uncertain"])
def test_lost_reservation_cannot_continue_execution(components, state, monkeypatch):
    driver, custody, _, host = components
    launch = driver.launch

    def transition(*args):
        ticket = launch(*args)
        custody.reservation_override = state
        return ticket

    monkeypatch.setattr(driver, "launch", transition)
    with pytest.raises(native.Held):
        host.invoke("execute", driver.plan)
    assert len(driver.calls) == custody.cleanups == 1
    assert custody.handoff is None


@pytest.mark.parametrize("boundary", ["stop", "guard"])
@pytest.mark.parametrize("interruption", [KeyboardInterrupt, SystemExit])
def test_interrupted_stop_still_attempts_cancellation(components, boundary, interruption, monkeypatch):
    from contextlib import contextmanager

    driver, custody, _, host = components
    custody.finalize_result = None
    stop = custody.stop_handoff
    guard = custody.guard
    stopped = []

    def fail():
        stopped.append(True)
        raise interruption()

    def interrupt_when_stopping(plan):
        stop(plan)
        fail()

    @contextmanager
    def interrupt_stop_guard():
        if host._terminal and not stopped:
            fail()
        with guard():
            yield

    if boundary == "stop":
        monkeypatch.setattr(custody, "stop_handoff", interrupt_when_stopping)
    else:
        monkeypatch.setattr(custody, "guard", interrupt_stop_guard)
    cancelled = []

    def cancel(plan):
        cancelled.append(plan)
        return True

    monkeypatch.setattr(custody, "cancel_and_reconcile", cancel)
    with pytest.raises((native.Held, interruption)):
        host.invoke("execute", driver.plan)
    assert stopped and cancelled == [driver.plan]
    with pytest.raises(native.Held, match="handoff-held"):
        host.invoke("verify", driver.plan, driver.result)



@pytest.mark.parametrize("state", ["reserved","uncertain","not-authorized","ack-only"])
def test_unusable_slot_cannot_substitute_reservation_ack(components,state):
    driver,custody,_,host=components
    if state=="not-authorized":
        custody.authorized_unused=False
    else:
        custody.reservation_override=state if state!="ack-only" else "absent"
    with pytest.raises(native.Held):
        host.invoke("execute",driver.plan)
    assert not custody.trace and not driver.calls and not list(driver.store().iterdir())


@pytest.mark.parametrize("signal", [KeyboardInterrupt, SystemExit])
def test_stop_interruption_reconciles(components,signal):
    driver,custody,_,host=components
    def interrupt(plan):
        raise signal()
    custody.stop_handoff=interrupt

    # A failed stop must still reach containment. The normal fixture's
    # cancellation helper assumes a successful stop, so observe the attempt.
    def cancel(plan):
        custody.cleanups += 1
        return True

    custody.cancel_and_reconcile=cancel
    custody.spend_fault=lambda: (_ for _ in ()).throw(RuntimeError("synthetic stop"))
    with pytest.raises((native.Held,signal)):
        host.invoke("execute",driver.plan)
    assert custody.cleanups==1
    assert not driver.calls


@pytest.mark.parametrize("mode", ["execute", "verify"])
def test_final_guard_revalidates_native_deadline_before_return(components, mode, monkeypatch):
    driver, custody, _, host = components
    if mode == "verify":
        assert host.invoke("execute", driver.plan) == "accepted"
    native_call = native.linked_acceptance
    readback = custody.read_handoff
    returned = []

    def transition(*args, **kwargs):
        result = native_call(*args, **kwargs)
        returned.append(result)
        return result

    def expire_after_final_read(plan):
        proof = readback(plan)
        if returned:
            monkeypatch.setattr(native, "time", type("Clock", (), {
                "time": staticmethod(lambda: plan.expires),
            }))
        return proof

    monkeypatch.setattr(native, "linked_acceptance", transition)
    monkeypatch.setattr(custody, "read_handoff", expire_after_final_read)
    with pytest.raises(native.Held, match="deadline-expired"):
        host.invoke(mode, driver.plan, None if mode == "execute" else driver.result)
    assert returned == ["accepted" if mode == "execute" else "verified-for-handoff"]
    assert custody.cleanups == int(mode == "execute")
    assert custody.terminal is (mode == "execute")


@pytest.mark.parametrize("mode", ["execute", "verify"])
@pytest.mark.parametrize("field", ["permit", "designation"])
def test_validly_shaped_replacement_grant_cannot_widen_final_guard(components, mode, field, monkeypatch):
    driver, custody, _, host = components
    if mode == "verify":
        assert host.invoke("execute", driver.plan) == "accepted"
    native_call = native.linked_acceptance

    def change_after_return(*args, **kwargs):
        result = native_call(*args, **kwargs)
        driver.authority = replace(driver.authority, **{field: native.digest("replacement")})
        return result

    monkeypatch.setattr(native, "linked_acceptance", change_after_return)
    with pytest.raises(native.Held, match="authority-changed"):
        host.invoke(mode, driver.plan, None if mode == "execute" else driver.result)
    assert custody.cleanups == int(mode == "execute")
