from concurrent.futures import ThreadPoolExecutor
from contextlib import closing, contextmanager
import json
import os
import sqlite3

import pytest

import mac_linked_confirmation_store as store
import wave_linked_acceptance as native
from .test_mac_linked_writer import ProtectedFixture
from .test_linked_acceptance import FixtureHost
from mac_linked_writer import MacWriterHost



class DisposableAuthority:
    """Synthetic durable authority, separately reopened in restart controls."""

    def __init__(self, database):
        self.database = database
        self.answer = True
        with closing(sqlite3.connect(database)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS reservation (slot TEXT PRIMARY KEY)")

    def holds(self, slot):
        with closing(sqlite3.connect(self.database)) as db:
            return db.execute("SELECT 1 FROM reservation WHERE slot = ?", (slot,)).fetchone() is not None

    def reserve_once(self, slot, writer, challenge):
        try:
            with closing(sqlite3.connect(self.database)) as db, db:
                db.execute("INSERT INTO reservation VALUES (?)", (slot,))
        except sqlite3.IntegrityError:
            return False
        return self.answer


@pytest.fixture
def protected_store(tmp_path):
    store_dir = tmp_path / "writer-records"
    store_dir.mkdir()
    return store_dir, DisposableAuthority(tmp_path / "fixture-authority.sqlite")

@contextmanager
def directory_handle(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        yield fd
    finally:
        os.close(fd)


def test_competing_writers_cannot_reserve_one_slot_twice(protected_store):
    tmp_path, authority = protected_store
    slot, writer, challenge = (native.digest(x) for x in ("slot", "writer", "challenge"))
    with directory_handle(tmp_path) as fd, ThreadPoolExecutor(4) as pool:
        results = list(pool.map(lambda _: store.reserve_confirmation(fd, slot, writer, challenge, authority=authority),
                                range(8)))
    assert sum(results) == 1
    assert [p.name for p in tmp_path.iterdir()] == [slot + ".confirmation"]
    assert json.loads(next(tmp_path.iterdir()).read_bytes())["challenge"] == challenge


@pytest.mark.parametrize("object_kind", ["symlink", "partial-file", "directory"])
def test_existing_or_uncertain_object_holds_reservation(protected_store, object_kind):
    tmp_path, authority = protected_store
    slot = native.digest("slot")
    occupied = tmp_path / (slot + ".confirmation")
    if object_kind == "symlink":
        occupied.symlink_to(tmp_path / "absent")
    elif object_kind == "directory":
        occupied.mkdir()
    else:
        occupied.write_bytes(b"incomplete")
    with directory_handle(tmp_path) as fd:
        assert not store.reserve_confirmation(fd, slot, native.digest("writer"), native.digest("challenge"), authority=authority)
    assert sorted(p.name for p in tmp_path.iterdir()) == [occupied.name]


def test_directory_sync_failure_never_clears_record(protected_store, monkeypatch):
    tmp_path, authority = protected_store
    slot, writer, challenge = (native.digest(x) for x in ("slot", "writer", "challenge"))
    with directory_handle(tmp_path) as fd:
        fsync = os.fsync

        def fail_directory_sync(target):
            if target == fd:
                raise OSError("fixture uncertain directory sync")
            fsync(target)

        with monkeypatch.context() as patch:
            patch.setattr(store.os, "fsync", fail_directory_sync)
            assert not store.reserve_confirmation(fd, slot, writer, challenge, authority=authority)
        assert not store.reserve_confirmation(fd, slot, writer, challenge, authority=authority)
    assert (tmp_path / (slot + ".confirmation")).is_file()


def test_pre_spend_loss_survives_fresh_writer_with_actual_reservation(tmp_path):
    ledger = tmp_path / "fixture-ledger"
    reservations = tmp_path / "fixture-reservations"
    ledger.mkdir()
    reservations.mkdir()
    driver = FixtureHost(ledger)
    authority = DisposableAuthority(tmp_path / "fixture-authority.sqlite")

    class DurableFixture(ProtectedFixture):
        def observe(self, plan):
            from dataclasses import replace
            observation = super().observe(plan)
            return replace(observation, reservation="reserved" if authority.holds(self.slot) else "absent")

        def reserve_confirmation(self, plan, slot, writer, challenge):
            assert self.gate.locked()
            with directory_handle(reservations) as fd:
                self.reserved = store.reserve_confirmation(fd, slot, writer, challenge, authority=authority)
            return self.reserved

    custody = DurableFixture(driver)
    original = custody.confirmation
    custody.confirmation = None
    host = MacWriterHost(driver, custody, custody.writer, custody.challenge, admitted_by_os=lambda: True)
    with pytest.raises(native.Held, match="confirmation-held"):
        host.invoke("execute", driver.plan)
    assert not list(ledger.iterdir())
    restarted = DurableFixture(driver)
    restarted.confirmation = original
    fresh = MacWriterHost(driver, restarted, restarted.writer, restarted.challenge,
                          admitted_by_os=lambda: True)
    with pytest.raises(native.Held, match="unused-slot-unconfirmed"):
        fresh.invoke("inspect", driver.plan)
    with pytest.raises(native.Held, match="confirmation-reservation-held"):
        fresh.invoke("execute", driver.plan)
    assert [p.name for p in reservations.iterdir()] == [custody.slot + ".confirmation"]
    assert not list(ledger.iterdir()) and not driver.calls

@pytest.mark.parametrize("uncertainty", ["barrier-unknown", "local-sync-failed"])
def test_uncertain_reservation_stays_held_after_local_loss(protected_store, monkeypatch, uncertainty):
    directory, authority = protected_store
    slot, writer, challenge = (native.digest(x) for x in ("slot", "writer", "challenge"))
    if uncertainty == "barrier-unknown":
        authority.answer = None
    with directory_handle(directory) as fd:
        fsync = os.fsync

        def sync(target):
            if target == fd and uncertainty == "local-sync-failed":
                raise OSError("fixture uncertain local sync")
            fsync(target)

        with monkeypatch.context() as patch:
            patch.setattr(store.os, "fsync", sync)
            assert not store.reserve_confirmation(fd, slot, writer, challenge, authority=authority)
    local = directory / (slot + ".confirmation")
    assert local.is_file() == (uncertainty == "local-sync-failed")
    local.unlink(missing_ok=True)
    reopened = DisposableAuthority(authority.database)
    with directory_handle(directory) as fd:
        assert not store.reserve_confirmation(fd, slot, writer, challenge, authority=reopened)
    assert not list(directory.iterdir())


@pytest.mark.parametrize("fault", ["short-write", "readback"])
def test_partial_reservation_never_rearms(protected_store, monkeypatch, fault):
    directory, authority = protected_store
    slot, writer, challenge = (native.digest(x) for x in ("slot", "writer", "challenge"))
    original = os.fdopen

    @contextmanager
    def intercepted(fd, mode):
        with original(fd, mode) as stream:
            if mode == "wb" and fault == "short-write":
                write = stream.write
                stream.write = lambda raw: write(raw[:-1])
            elif mode == "rb" and fault == "readback":
                stream.read = lambda size: b""
            yield stream

    with directory_handle(directory) as fd:
        with monkeypatch.context() as patch:
            patch.setattr(store.os, "fdopen", intercepted)
            assert not store.reserve_confirmation(fd, slot, writer, challenge, authority=authority)
        assert authority.holds(slot)
        (directory / (slot + ".confirmation")).unlink()
        fresh = DisposableAuthority(authority.database)
        assert not store.reserve_confirmation(fd, slot, writer, challenge, authority=fresh)
        assert not list(directory.iterdir())
