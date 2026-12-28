"""Release-side wiring for an already admitted writer.

The deployment must supply the pinned directory handle, independent records,
authenticated peer and evidence services. No enrollment or active adapter is
distributed here. The writer keeps its directory handle open for its lifetime.
"""
from __future__ import annotations

from concurrent.futures import Future
from contextlib import contextmanager
from dataclasses import dataclass
import os
from pathlib import Path
import stat
import time
from typing import Callable, Iterator, Protocol

from mac_linked_confirmation_store import ReservationAuthority, matches_reservation, reserve_confirmation
from mac_linked_writer import Confirmation, Handoff, MacWriterHost, Observation, Records
from mac_linked_writer_bridge import WriterBridge, WriterRequest
import wave_linked_acceptance as native


class ProtectedRecords(Records, ReservationAuthority, Protocol):
    """One independent authority serializes reservations and withdrawals."""


@dataclass(frozen=True)
class Workload:
    """Release callbacks. Each intent must be durable before nonblocking submit.

    The cutoff is the earliest authenticated submission deadline, including
    consent expiry and enough reserve for cancellation, teardown and proof.
    The supervisor enforces termination even if the writer is lost.
    """
    intent: Callable[[native.Plan, str], bool]
    submit: Callable[[native.Plan, str], Future]
    teardown: Callable[[native.Plan], str]
    cutoff: Callable[[native.Plan], int]


class _Store:
    def __init__(self, fd: int, path: Path):
        self.fd, self.path = fd, path
        self.identity = os.fstat(fd)
        self.check()

    def check(self) -> None:
        info = os.fstat(self.fd)
        native.require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.geteuid()
                       and stat.S_IMODE(info.st_mode) == 0o700
                       and os.path.samestat(self.identity, info)
                       and self.path.resolve(strict=True) == self.path
                       and os.path.samestat(info, self.path.lstat()), "store-changed")


class _Custody:
    def __init__(self, records: ProtectedRecords, store: _Store):
        self.records, self.store = records, store
        self.admission: Confirmation | None = None

    @contextmanager
    def guard(self) -> Iterator[None]:
        # Stop and cancellation must remain reachable after local store loss.
        with self.records.guard():
            yield

    def observe(self, plan: native.Scope) -> Observation:
        self.store.check()
        return self.records.observe(plan)

    def expected_progress(self, plan: native.Plan) -> str:
        return self.records.expected_progress(plan)

    def reserve_confirmation(self, plan: native.Plan, slot: str, writer: str,
                             challenge: str) -> bool:
        self.store.check()
        return reserve_confirmation(self.store.fd, slot, writer, challenge, authority=self.records)

    def read_confirmation(self, plan: native.Plan) -> Confirmation | None:
        return self.records.read_confirmation(plan)

    def spend(self, plan: native.Plan, exact: Confirmation) -> bool:
        if self.records.spend(plan, exact) is not True:
            return False
        self.admission = exact
        return True

    def record_handoff(self, plan: native.Plan, exact: Handoff) -> bool:
        return self.records.record_handoff(plan, exact)

    def read_handoff(self, plan: native.Plan) -> Handoff | None:
        proof = self.records.read_handoff(plan)
        if type(proof) is not Handoff or type(proof.admission) is not Confirmation:
            return None
        admission = proof.admission
        self.store.check()
        slot = native.digest([plan.repository, plan.run, plan.phase])
        if admission.slot != slot or not matches_reservation(
                self.store.fd, slot, admission.writer, admission.challenge):
            return None
        return proof

    def stop_handoff(self, plan: native.Plan) -> bool:
        return self.records.stop_handoff(plan)

    def cancel_and_reconcile(self, plan: native.Plan) -> bool:
        return self.records.cancel_and_reconcile(plan)


class _Driver:
    """Ordered execution. The independent driver owns verification and sealing."""

    def __init__(self, driver: native.Host, custody: _Custody, work: Workload):
        self.driver, self.custody, self.work = driver, custody, work
        self.deadline: float | None = None
        self.deadline_utc = 2**63

    def store(self) -> Path:
        self.custody.store.check()
        path = self.driver.store()
        native.require(path == self.custody.store.path, "store-changed")
        return path

    @contextmanager
    def guard(self, plan: native.Scope) -> Iterator[native.Authority]:
        with self.driver.guard(plan) as grant:
            yield grant

    def _remaining(self, plan: native.Plan) -> float:
        admission = self.custody.admission
        cutoff = self.work.cutoff(plan)
        if admission is None or type(cutoff) is not int:
            raise native.Held("work-held")
        now = time.monotonic()
        self.deadline_utc = min(self.deadline_utc, cutoff, admission.cutoff, plan.expires)
        bound = now + (self.deadline_utc - time.time())
        self.deadline = bound if self.deadline is None else min(self.deadline, bound)
        remaining = self.deadline - now
        native.require(remaining > 0, "work-expired")
        return remaining

    def prepare_launch(self, plan: native.Plan, cases: tuple[str, ...]) -> int:
        self._remaining(plan)
        native.require(len(cases) == 1 and self.work.intent(plan, cases[0]) is True,
                       "intent-unconfirmed")
        self._remaining(plan)
        return self.deadline_utc

    def launch(self, plan: native.Plan, cases: tuple[str, ...]) -> Future:
        native.require(self.deadline is not None and time.monotonic() < self.deadline
                       and time.time() < self.deadline_utc, "work-expired")
        return self.work.submit(plan, cases[0])

    def run(self, plan: native.Plan, dispatch: Callable[[tuple[str, ...]], Future]) -> native.Result:
        passed = []
        for case, _ in plan.cases:
            ticket = dispatch((case,))
            receipt = ticket.result(timeout=self._remaining(plan))
            self._remaining(plan)
            native.require(native.pin(receipt), "invalid-receipt")
            passed.append((case, receipt))
        return native.Result(plan.identity(), tuple(passed), self.work.teardown(plan))

    def verify(self, plan: native.Plan, result: native.Result) -> bool:
        return self.driver.verify(plan, result)

    def seal(self, plan: native.Plan, completion: str) -> bool:
        return self.driver.seal(plan, completion)

    def sealed(self, plan: native.Plan, completion: str) -> bool:
        return self.driver.sealed(plan, completion)


def enrolled_writer(*, policy: str, directory_fd: int, driver: native.Host,
                    records: ProtectedRecords, work: Workload, writer: str, challenge: str,
                    admitted_by_os: Callable[[], bool],
                    resolve: Callable[[str], WriterRequest]) -> WriterBridge:
    """Construct inside the protected process from release-owned capabilities."""
    native.require(native.pin(policy) and admitted_by_os() is True, "writer-unavailable")
    store = _Store(directory_fd, driver.store())
    custody = _Custody(records, store)
    runner = _Driver(driver, custody, work)
    host = MacWriterHost(runner, custody, writer, challenge, admitted_by_os=admitted_by_os,
                         prepare_launch=runner.prepare_launch)

    def read(verb: str) -> WriterRequest:
        store.check()
        request = resolve(verb)
        native.require(type(request) is WriterRequest
                       and type(request.plan) in (native.Scope, native.Plan)
                       and request.plan.policy == policy, "different-policy")
        return request

    return WriterBridge(host, read)
