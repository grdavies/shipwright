"""Irreversible confirmation reservation for the protected writer.

The release provisions and pins the directory descriptor. This component
creates no directory or native acceptance slot. It may only be called while
holding the writer's shared custody guard. The protected backend remains
responsible for authenticating the decision and excluding restores.
"""
from __future__ import annotations

import json
import os
import stat
from typing import Protocol

import wave_linked_acceptance as native


class ReservationAuthority(Protocol):
    def reserve_once(self, slot: str, writer: str, challenge: str) -> bool:
        """Independently and durably hold the slot before local file creation.

        Return exactly True only after readback. An ambiguous transition must
        remain held across restart even when the local reservation is absent.
        """
        ...


def reserve_confirmation(directory_fd: int, slot: str, writer: str, challenge: str,
                         *, authority: ReservationAuthority) -> bool:
    """Reserve the permanent slot's single confirmation attempt, without charging it.

    Hold the independent slot first. Local loss or a short write cannot
    authorize a second attempt. The resulting file only supplements custody.
    """
    if not all(map(native.pin, (slot, writer, challenge))):
        return False
    filename = slot + ".confirmation"
    payload = (json.dumps({"schema": 1, "slot": slot, "writer": writer,
                           "challenge": challenge}, sort_keys=True) + "\n").encode()
    try:
        if not stat.S_ISDIR(os.fstat(directory_fd).st_mode):
            return False
        try:
            reserved = authority.reserve_once(slot, writer, challenge)
        except Exception:
            return False
        if reserved is not True:
            return False
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
        fd = os.open(filename, flags, 0o600, dir_fd=directory_fd)
        with os.fdopen(fd, "wb") as stream:
            if stream.write(payload) != len(payload):
                return False
            stream.flush()
            os.fsync(stream.fileno())
            written = os.fstat(stream.fileno())
        os.fsync(directory_fd)
        fd = os.open(filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC,
                     dir_fd=directory_fd)
        with os.fdopen(fd, "rb") as stream:
            found = os.fstat(stream.fileno())
            return (stat.S_ISREG(found.st_mode) and found.st_nlink == 1
                    and stat.S_IMODE(found.st_mode) == 0o600
                    and (found.st_dev, found.st_ino) == (written.st_dev, written.st_ino)
                    and stream.read(len(payload) + 1) == payload)
    except OSError:
        return False
