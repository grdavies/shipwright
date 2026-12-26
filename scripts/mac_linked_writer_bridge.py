"""Verb-only bridge inside the release writer, after OS admission.

The release embeds the dispatcher and privately owns the resolver. No program
entry point, service, path argument, caller-selected resolver or retry exists.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import wave_linked_acceptance as native
from mac_linked_writer import MacWriterHost


@dataclass(frozen=True)
class WriterRequest:
    """Resolved by the release from enrolled, protected records."""

    plan: native.Scope
    completed: native.Result | None = None


_OUTCOMES = {
    "assess": "eligible-for-preparation",
    "inspect": "eligible",
    "execute": "accepted",
    "verify": "verified-for-handoff",
}


class WriterBridge:
    def __init__(self, host: MacWriterHost, resolve: Callable[[str], WriterRequest]):
        self._host = host
        self._resolve = resolve

    def __call__(self, verb: str) -> str:
        if type(verb) is not str or verb not in _OUTCOMES:
            return "held"
        try:
            outcome = self._host.invoke_resolved(verb, self._resolve)
        except Exception:
            return "held"
        return outcome if outcome == _OUTCOMES[verb] else "held"
