"""Use the shipped scheduler with disposable authority and no binding activation."""
from dataclasses import replace
import json

import pytest

import wave_linked_acceptance as api
from .test_linked_acceptance import FixtureHost


class OrderedHost(FixtureHost):
    def __init__(self, path, fault=""):
        super().__init__(path)
        self.fault = fault
        self.steps = []
        self.admission = None
        self.readback_count = 0
        self.runner_returned = False
        self.verification_returned = False
        self.lost = False

    def consume_admission(self, plan, slot, permit):
        assert self.lock.locked()
        assert not list(self.directory.glob("*.claim"))
        self.steps.append("admission")
        assert plan == self.plan and permit == self.authority.permit
        assert slot == api.digest([plan.repository, plan.run, plan.phase])
        assert self.admission is None
        self.admission = (slot, permit)
        if self.fault == "different-store":
            self.directory = self.directory.parent
        return self.fault != "admission-refused"

    def confirm_claim(self, plan, slot, fingerprint):
        assert self.lock.locked()
        assert plan == self.plan and self.admission == (slot, self.authority.permit)
        claim = json.loads((self.directory / (slot + ".claim")).read_bytes())
        assert fingerprint == api.digest(claim)
        assert claim["acceptanceUsed"] == 1 and claim["retryCharge"] == 0
        assert claim["attempts"] == self.plan.attempts and claim["permit"] == self.authority.permit
        self.steps.append("readback")
        self.readback_count += 1
        if (self.fault == "before-verify" and self.runner_returned) or (
            self.fault == "after-verify" and self.verification_returned
        ):
            self.lost = True
            return False
        if self.fault == "nonboolean-readback":
            return 1
        if self.fault == "expiry":
            self.expired[0] = True
            return True
        if self.fault == "claim-lost-during-readback":
            (self.directory / (slot + ".claim")).rename(self.directory / "uncertain")
            return True
        return self.fault != "readback-refused" and (
            self.fault != "readback-lost" or self.readback_count <= 2
        )

    def run(self, plan, dispatch):
        self.steps.append("runner")
        result = super().run(plan, dispatch)
        self.runner_returned = True
        self.steps.append("returned")
        return result

    def verify(self, plan, result):
        self.steps.append("verify")
        accepted = super().verify(plan, result)
        self.verification_returned = True
        return accepted


def test_native_orders_permit_claim_and_readback_before_runner(tmp_path):
    host = OrderedHost(tmp_path)
    assert api.linked_acceptance(host.plan, host, execute=True) == "accepted"
    assert host.steps[:3] == ["admission", "readback", "runner"]
    assert host.steps[-4:] == ["returned", "readback", "verify", "readback"]
    assert host.readback_count == len(host.calls) + 3
    assert len(host.calls) == len(host.plan.cases)
    with pytest.raises(api.Held):
        api.linked_acceptance(host.plan, host, execute=True)
    assert host.steps.count("admission") == 1


@pytest.mark.parametrize("fault", ["admission-refused", "different-store"])
def test_native_refuses_before_claim(tmp_path, fault):
    host = OrderedHost(tmp_path, fault)
    with pytest.raises(api.Held):
        api.linked_acceptance(host.plan, host, execute=True)
    assert host.steps == ["admission"] and not list(tmp_path.iterdir())
    assert not host.calls


@pytest.mark.parametrize("fault", ["readback-refused", "nonboolean-readback", "claim-lost-during-readback"])
def test_durable_claim_or_uncertain_history_is_held_before_runner(tmp_path, fault):
    host = OrderedHost(tmp_path, fault)
    with pytest.raises(api.Held):
        api.linked_acceptance(host.plan, host, execute=True)
    assert host.steps == ["admission", "readback"] and not host.calls
    assert not list(tmp_path.glob("*.result"))
    assert len(list(tmp_path.glob("*.claim"))) == (fault != "claim-lost-during-readback")
    if fault == "claim-lost-during-readback":
        assert (tmp_path / "uncertain").is_file()


@pytest.mark.parametrize("fault", ["before-verify", "after-verify"])
def test_no_publication_on_readback_loss(tmp_path, fault):
    host = OrderedHost(tmp_path, fault)
    with pytest.raises(api.Held, match="uncertain-closeout"):
        api.linked_acceptance(host.plan, host, execute=True)
    assert host.lost and host.runner_returned
    assert host.verification_returned == (fault == "after-verify")
    assert host.completion is None
    assert len(host.calls) == len(host.plan.cases)
    assert len(list(tmp_path.glob("*.claim"))) == 1
    assert not list(tmp_path.glob("*.result"))


def test_loss_after_first_effect_stops_next_case(tmp_path):
    host = OrderedHost(tmp_path, "readback-lost")
    with pytest.raises(api.Held):
        api.linked_acceptance(host.plan, host, execute=True)
    assert len(host.calls) == 1
    assert len(list(tmp_path.glob("*.claim"))) == 1
    assert not list(tmp_path.glob("*.result"))


@pytest.mark.parametrize("method", ["consume_admission", "confirm_claim"])
def test_old_or_incomplete_host_can_inspect_but_cannot_claim(tmp_path, method):
    host = OrderedHost(tmp_path)
    setattr(host, method, None)
    assert api.linked_acceptance(host.plan, host) == "eligible"
    with pytest.raises(api.Held, match="host-contract-unavailable"):
        api.linked_acceptance(host.plan, host, execute=True)
    assert not host.steps and not list(tmp_path.iterdir())


def test_expiry_while_witness_reads_back_stops_runner(tmp_path, monkeypatch):
    host = OrderedHost(tmp_path, "expiry")
    host.expired = [False]
    now = host.plan.expires - 1
    monkeypatch.setattr(api.time, "time", lambda: host.plan.expires if host.expired[0] else now)
    with pytest.raises(api.Held, match="deadline-expired"):
        api.linked_acceptance(host.plan, host, execute=True)
    assert host.steps == ["admission", "readback"]
    assert not host.calls and not list(tmp_path.glob("*.result"))
    assert len(list(tmp_path.glob("*.claim"))) == 1


def test_no_compiled_binding(tmp_path):
    assert api.RELEASE is None
    with pytest.raises(api.Held, match="no-approved-policy"):
        api.release_binding(tmp_path, "inspect")
