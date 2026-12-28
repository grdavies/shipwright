"""Release-side Host integration. Import only inside the qualified writer.

No resolver, service name, environment configuration or active Binding is
provided. The OS admission layer and the independent authority are separate
release dependencies. No repository-supplied object implements either port.
"""
from __future__ import annotations

from concurrent.futures import Future
from contextlib import contextmanager
from dataclasses import asdict, dataclass
import os
from pathlib import Path
from threading import Lock, get_ident
from typing import TYPE_CHECKING, Callable, ContextManager, Iterator, Protocol

import wave_linked_acceptance as native

if TYPE_CHECKING:
    from mac_linked_writer_bridge import WriterRequest


@dataclass(frozen=True)
class Confirmation:
    """Exact decision read from the trusted owner interaction by the writer."""

    slot: str
    plan: str
    designation: str
    permit: str
    challenge: str
    writer: str
    not_before: int
    cutoff: int


@dataclass(frozen=True)
class Observation:
    """Read through the independently qualified custody path, under its guard."""

    generation: str
    history: str
    progress: str
    writer: str
    now: int
    pending_withdrawal: bool
    authorized_unused: bool
    reservation: str
    spent: Confirmation | None
    claim: str | None


@dataclass(frozen=True)
class Handoff:
    """Affirmative final outcome held by the independent custody authority."""

    admission: Confirmation
    claim: str
    completion: str
    generation: str
    history: str
    progress: str
    finished_at: int


class Records(Protocol):
    """Privately linked enrolled backend. No filesystem fallback is supported."""

    def guard(self) -> ContextManager[None]:
        """Serialize with withdrawal intake, admission, claims and submissions."""
        ...

    def observe(self, plan: native.Scope) -> Observation:
        """Authenticate custody and release, verify history, read trusted time."""
        ...

    def expected_progress(self, plan: native.Plan) -> str:
        """Return the current writer's committed progress, independent of observe()."""
        ...

    def read_confirmation(self, plan: native.Plan) -> Confirmation | None:
        """Return the authenticated response for the reserved live interaction."""
        ...

    def spend(self, plan: native.Plan, exact: Confirmation) -> bool:
        """Irreversibly consume the reserved decision, with durable readback."""
        ...

    def record_handoff(self, plan: native.Plan, exact: Handoff) -> bool:
        """Finalize success only once, under the guard, with no pending stop.

        Unknown or incomplete publication must not become affirmative. A later
        terminal stop supersedes any record, including a partially returned one.
        """
        ...

    def read_handoff(self, plan: native.Plan) -> Handoff | None:
        """Independently read affirmative history without claiming or consuming.

        Stopped, ambiguous, restored or incomplete finalization returns no proof.
        An outage or ambiguous stop acknowledgement must never make a partially
        published affirmative record visible to a fresh reader.
        """
        ...

    def stop_handoff(self, plan: native.Plan) -> bool:
        """Under the guard, durably forbid handoff for the spent admission.

        The backend must hold an unknown stop across restart even when it cannot
        acknowledge it to this caller.
        """
        ...

    def cancel_and_reconcile(self, plan: native.Plan) -> bool:
        """Serialize stop; independently verify cancellation and bounded cleanup."""
        ...


class Custody(Records, Protocol):
    def reserve_confirmation(self, plan: native.Plan, slot: str, writer: str,
                             challenge: str) -> bool:
        """Durably reserve this confirmation attempt before reading it.

        Under the same withdrawal guard, reject prior reservations, spent
        records, or uncertain history. This does not charge the native slot.
        """
        ...


class MacWriterHost:
    """Own the native Host inside the release writer, on one live executor."""

    def __init__(self, driver: native.Host, custody: Custody, writer: str, challenge: str,
                 *, admitted_by_os: Callable[[], bool],
                 prepare_launch: Callable[[native.Plan, tuple[str, ...]], int] | None = None):
        native.require(native.pin(writer) and native.pin(challenge), "writer-unavailable")
        self._driver = driver
        self._custody = custody
        self._admitted_by_os = admitted_by_os
        self._prepare_launch = prepare_launch
        self._writer, self._challenge = writer, challenge
        self._pid = os.getpid()
        self._entry = Lock()
        self._scope: native.Scope | None = None
        self._mode: str | None = None
        self._executor: int | None = None
        self._grant: native.Authority | None = None
        self._native_grant: native.Authority | None = None
        self._consumed: Confirmation | None = None
        self._claim: str | None = None
        self._generation: str | None = None
        self._history: str | None = None
        self._confirmation_started = False
        self._spent_or_uncertain = False
        self._last_time: int | None = None
        self._completion: str | None = None
        self._terminal = False
        self._read_handoff: Handoff | None = None

    def invoke(self, verb: str, plan: native.Scope,
               completed: native.Result | None = None) -> str:
        """Direct internal use with a plan already resolved by the writer."""
        return self._invoke(verb, lambda: (plan, completed))

    def invoke_resolved(self, verb: str, resolve: Callable[[str], WriterRequest]) -> str:
        """Resolve protected records only on an admitted, exclusive invocation."""
        from mac_linked_writer_bridge import WriterRequest

        def read() -> tuple[native.Scope, native.Result | None]:
            request = resolve(verb)
            native.require(type(request) is WriterRequest, "invalid-command")
            return request.plan, request.completed

        return self._invoke(verb, read)

    def _invoke(self, verb: str,
                read: Callable[[], tuple[native.Scope, native.Result | None]]) -> str:
        self._check_os()
        native.require(verb in ("assess", "inspect", "execute", "verify"), "invalid-command")
        native.require(self._entry.acquire(blocking=False), "writer-busy")
        try:
            native.require(verb != "execute" or not self._confirmation_started, "session-held")
            native.require(verb != "verify" or not self._terminal, "handoff-held")
            if verb == "execute":
                self._confirmation_started = True
            plan, completed = read()
            native.require((verb == "assess" and type(plan) is native.Scope)
                           or (verb != "assess" and type(plan) is native.Plan), "invalid-command")
            native.require((verb == "verify") == (completed is not None), "invalid-command")
            self._scope, self._mode, self._executor = plan, verb, get_ident()
            try:
                outcome = native.linked_acceptance(plan, self, execute=verb == "execute",
                                                   completed=completed)
                if verb == "execute":
                    native.require(outcome == "accepted", "finalization-held")
                    self._finish_execution(plan)
                if verb == "verify":
                    native.require(outcome == "verified-for-handoff", "handoff-held")
                    self._finish_verification(plan)
                return outcome
            except BaseException as error:
                if verb == "execute" and self._spent_or_uncertain:
                    self._stop_execution(plan)
                if isinstance(error, Exception) and not isinstance(error, native.Held):
                    raise native.Held("writer-operation-held") from None
                raise
        finally:
            self._scope = self._mode = self._executor = self._grant = None
            self._read_handoff = self._native_grant = None
            self._entry.release()

    def _stop_execution(self, plan: native.Plan) -> None:
        self._terminal = True
        # Terminal custody must precede cancellation. Even if its acknowledgement
        # fails, still ask the protected authority to contain outstanding effects.
        def stop() -> bool:
            with self._custody.guard():
                return self._custody.stop_handoff(plan)

        try:
            stopped = stop()
        except BaseException:
            stopped = False
        try:
            cleaned = self._custody.cancel_and_reconcile(plan)
        except Exception:
            cleaned = False
        native.require(stopped is True and cleaned is True, "cleanup-unconfirmed")

    def _bound_handoff(self, plan: native.Plan, proof: Handoff | None,
                       completion: str) -> Handoff:
        observed = self._observe(plan)
        grant = self._grant
        native.require(type(proof) is Handoff and grant is not None, "handoff-held")
        admission = proof.admission
        native.require(type(admission) is Confirmation
                       and type(admission.cutoff) is int
                       and type(admission.not_before) is int
                       and admission.slot == native.digest([plan.repository, plan.run, plan.phase])
                       and admission.plan == plan.identity()
                       and admission.designation == grant.designation
                       and admission.permit == grant.permit
                       and native.pin(admission.writer) and native.pin(admission.challenge)
                       and admission == observed.spent
                       and native.pin(proof.claim) and proof.claim == observed.claim
                       and native.pin(completion) and proof.completion == completion
                       and proof.generation == observed.generation
                       and proof.history == observed.history
                       and native.pin(proof.progress) and proof.progress == observed.progress
                       and proof.progress == self._custody.expected_progress(plan)
                       and type(proof.finished_at) is int
                       and 0 <= admission.not_before <= proof.finished_at <= observed.now
                       < admission.cutoff <= plan.expires, "handoff-held")
        return proof

    @contextmanager
    def _final_guard(self, plan: native.Plan) -> Iterator[None]:
        with self.guard(plan) as grant:
            native.validate(plan, grant)
            native.require(grant == self._native_grant, "authority-changed")
            yield
            native.validate(plan, grant)

    def _finish_execution(self, plan: native.Plan) -> None:
        # Native accepted only after its local seal, verification and final
        # authority check. Those alone never establish a handoff.
        with self._final_guard(plan):
            observed = self._observe(plan)
            admission, claim, completion = self._consumed, self._claim, self._completion
            if admission is None or claim is None or completion is None:
                raise native.Held("finalization-held")
            proof = Handoff(admission, claim, completion,
                            observed.generation, observed.history, observed.progress, observed.now)
            self._bound_handoff(plan, proof, completion)
            native.require(self._custody.record_handoff(plan, proof) is True, "finalization-held")
            readback = self._custody.read_handoff(plan)
            native.require(readback == proof, "handoff-held")
            self._bound_handoff(plan, readback, proof.completion)

    def _finish_verification(self, plan: native.Plan) -> None:
        with self._final_guard(plan):
            native.require(self._read_handoff is not None, "handoff-held")
            proof = self._custody.read_handoff(plan)
            native.require(proof == self._read_handoff, "handoff-held")
            self._bound_handoff(plan, proof, self._read_handoff.completion)

    def _check_os(self) -> None:
        if os.getpid() != self._pid:
            raise native.Held("writer-unavailable")
        try:
            admitted = self._admitted_by_os()
        except Exception:
            raise native.Held("writer-unavailable") from None
        native.require(admitted is True, "writer-unavailable")

    def _check_live(self, plan: native.Scope) -> None:
        self._check_os()
        native.require(self._scope == plan and self._executor == get_ident(), "writer-unavailable")

    def _observe(self, plan: native.Scope) -> Observation:
        self._check_live(plan)
        observed = self._custody.observe(plan)
        native.require(type(observed) is Observation
                       and all(map(native.pin, (observed.generation, observed.history)))
                       and observed.writer == self._writer
                       and type(observed.now) is int and 0 <= observed.now < plan.expires
                       and observed.pending_withdrawal is False, "custody-held")
        native.require(self._last_time is None or observed.now >= self._last_time, "time-uncertain")
        self._last_time = observed.now
        if self._mode in ("assess", "inspect"):
            native.require(observed.authorized_unused is True
                           and observed.reservation == "absent"
                           and observed.spent is None and observed.claim is None,
                           "unused-slot-unconfirmed")
        if self._mode == "execute":
            progress = self._custody.expected_progress(plan)
            native.require(native.pin(progress) and observed.progress == progress, "progress-held")
        if self._mode == "execute" and self._spent_or_uncertain:
            native.require(observed.reservation == "reserved", "confirmation-reservation-held")
            native.require(self._consumed is not None
                           and observed.generation == self._generation
                           and observed.history == self._history
                           and observed.spent == self._consumed
                           and observed.now < self._consumed.cutoff, "continuity-held")
            if self._claim is not None:
                native.require(observed.claim == self._claim, "claim-readback-held")
        return observed

    def store(self) -> Path:
        self._check_os()
        native.require(self._scope is not None and self._executor == get_ident(), "writer-unavailable")
        return self._driver.store()

    @contextmanager
    def guard(self, plan: native.Scope) -> Iterator[native.Authority]:
        self._check_live(plan)
        # Custody owns the single outer writer gate. The driver guard is an
        # observation supplier and must never reacquire the outer gate.
        with self._custody.guard(), self._driver.guard(plan) as grant:
            self._observe(plan)
            self._grant = grant
            try:
                yield grant
            finally:
                self._grant = None

    def consume_admission(self, plan: native.Plan, slot: str, permit: str) -> bool:
        self._check_live(plan)
        grant = self._grant
        native.require(self._mode == "execute" and grant is not None
                       and not self._spent_or_uncertain, "session-held")
        before = self._observe(plan)
        native.require(slot == native.digest([plan.repository, plan.run, plan.phase])
                       and before.spent is None and before.claim is None, "confirmation-held")
        native.require(before.authorized_unused is True and before.reservation == "absent",
                       "confirmation-reservation-held")
        native.require(self._custody.reserve_confirmation(plan, slot, self._writer,
                                                           self._challenge) is True,
                       "confirmation-reservation-held")

        def after_reservation() -> Observation:
            observed = self._observe(plan)
            native.require(observed.reservation == "reserved"
                           and observed.authorized_unused is True
                           and observed.spent is None and observed.claim is None,
                           "confirmation-reservation-held")
            native.require((observed.generation, observed.history, observed.progress)
                           == (before.generation, before.history, before.progress),
                           "confirmation-changed")
            return observed

        after_reservation()
        exact = self._custody.read_confirmation(plan)
        observed = after_reservation()
        native.require(type(exact) is Confirmation
                       and exact.slot == slot and exact.plan == plan.identity()
                       and exact.designation == grant.designation
                       and exact.permit == permit == grant.permit
                       and exact.challenge == self._challenge and exact.writer == self._writer
                       and type(exact.not_before) is int and type(exact.cutoff) is int
                       and 0 <= exact.not_before <= observed.now < exact.cutoff <= plan.expires,
                       "confirmation-held")
        # Ambiguous persistence consumes this in-memory session too.
        self._spent_or_uncertain = True
        self._native_grant = grant
        self._consumed, self._generation, self._history = exact, observed.generation, observed.history
        native.require(self._custody.spend(plan, exact) is True, "spend-unconfirmed")
        readback = self._observe(plan)
        native.require(readback.claim is None, "continuity-held")
        return True

    def confirm_claim(self, plan: native.Plan, slot: str, fingerprint: str) -> bool:
        native.require(self._mode == "execute" and self._grant is not None
                       and self._consumed is not None and self._consumed.slot == slot
                       and native.pin(fingerprint), "claim-readback-held")
        observed = self._observe(plan)
        native.require(observed.claim == fingerprint
                       and self._claim in (None, fingerprint), "claim-readback-held")
        self._claim = fingerprint
        return True

    def launch(self, plan: native.Plan, cases: tuple[str, ...]) -> Future:
        native.require(self._mode == "execute" and self._grant is not None
                       and self._claim is not None, "launch-held")
        self._observe(plan)
        if self._prepare_launch is not None:
            # Recording intent may consume time or lose authority. Recheck the
            # same grant and durable claim while still inside the outer guard.
            cutoff = self._prepare_launch(plan, cases)
            observed = self._observe(plan)
            native.require(type(cutoff) is int and observed.now < cutoff, "work-expired")
            native.validate(plan, self._grant)
            self._check_live(plan)
        return self._driver.launch(plan, cases)

    def run(self, plan: native.Plan, dispatch: Callable[[tuple[str, ...]], Future]) -> native.Result:
        self._check_live(plan)
        native.require(self._mode == "execute" and self._claim is not None, "run-held")
        return self._driver.run(plan, dispatch)

    def verify(self, plan: native.Plan, result: native.Result) -> bool:
        native.require(self._grant is not None, "verification-held")
        self._observe(plan)
        verified = self._driver.verify(plan, result)
        self._observe(plan)
        if self._mode == "verify":
            native.require(self._read_handoff is not None and self._grant is not None, "handoff-held")
            self._native_grant = self._grant
            proof = self._custody.read_handoff(plan)
            native.require(proof == self._read_handoff, "handoff-held")
            self._bound_handoff(plan, proof, self._read_handoff.completion)
            # The native completion fingerprint also commits to the claim. Do
            # not let a different custody claim ride on the valid local result.
            expected = native.digest({"claim": self._read_handoff.claim, "status": "accepted",
                                      "evidence": native.digest(asdict(result))})
            native.require(expected == self._read_handoff.completion, "handoff-held")
        return verified

    def seal(self, plan: native.Plan, completion: str) -> bool:
        native.require(self._mode == "execute" and self._grant is not None
                       and self._claim is not None, "seal-held")
        self._observe(plan)
        sealed = self._driver.seal(plan, completion)
        self._observe(plan)
        if sealed is True:
            self._completion = completion
        return sealed

    def sealed(self, plan: native.Plan, completion: str) -> bool:
        native.require(self._grant is not None, "seal-held")
        self._observe(plan)
        if self._mode == "verify":
            proof = self._bound_handoff(plan, self._custody.read_handoff(plan), completion)
        else:
            native.require(completion == self._completion, "seal-held")
        result = self._driver.sealed(plan, completion)
        self._observe(plan)
        if self._mode == "verify":
            readback = self._custody.read_handoff(plan)
            native.require(readback == proof, "handoff-held")
            self._read_handoff = self._bound_handoff(plan, readback, completion)
        return result
