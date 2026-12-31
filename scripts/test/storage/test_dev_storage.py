"""Storage safety tests delete only synthetic fixtures, never real development data."""
import json
import os
from pathlib import Path
import subprocess
import shutil
import sys
import time

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dev_storage as ds


@pytest.fixture
def store(tmp_path, monkeypatch):
    mount = tmp_path.resolve() / "External Volume"
    mount.mkdir()
    monkeypatch.setattr(ds, "mounted_identity", lambda p: "fixture-uuid" if p.is_dir() else (_ for _ in ()).throw(ds.StorageError("not mounted")))
    config = ds.configure(tmp_path / "local.json", mount, mount / "shipwright")
    yield ds.Store(config)
    # These fixtures deliberately contain fake Git markers and hardlinks. Remove
    # only the test-created mount so future real test runs need no force cleanup.
    shutil.rmtree(mount)


def completed(store, state="success", protected=False, age=9):
    run, lease = store.start("test", 1024 ** 2, protected)
    (store.root / run / "output" / "data").write_text("fixture payload")
    store.finish(run, 0 if state == "success" else 1)
    os.close(lease)
    with store.locked() as (fd, registry):
        with store.record(fd, run, registry["runs"][run]) as (child, record):
            record["completed"] = time.time() - age * 86400
            ds.write_json(child, "owner.json", record)
    return run


def test_default_config_follows_the_selected_checkout(tmp_path, monkeypatch):
    monkeypatch.delenv("SHIPWRIGHT_STORAGE_CONFIG", raising=False)
    repo = (tmp_path / "selected checkout").resolve()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    assert ds.default_config(repo) == repo / ".shipwright" / "dev-storage.json"


def test_dry_run_apply_latest_protected_unrelated_and_repeat(store):
    old = completed(store)
    protected = completed(store, protected=True)
    failed = completed(store, state="failed")
    latest = completed(store, age=0)
    unrelated = store.root / "legacy"
    unrelated.mkdir()
    (unrelated / "owner.json").write_text('{"project":"shipwright-source"}')
    before = sorted(str(p) for p in store.root.rglob("*"))
    report = store.report()
    assert before == sorted(str(p) for p in store.root.rglob("*"))
    assert {r["run"] for r in report["runs"] if r["eligible"]} == {old}
    assert report["eligible_allocated_bytes"] > 0
    store.report(apply=True, only=old)
    assert not (store.root / old).exists()
    assert all((store.root / r).exists() for r in (protected, failed, latest))
    assert unrelated.is_dir()
    assert not any(r["removed"] for r in store.report(apply=True)["runs"])


def test_active_and_interrupted_are_preserved_even_when_old(store):
    run, lease = store.start("scratch", 1024 ** 2)
    assert store.report(apply=True)["runs"][0]["reason"] == "active lease"
    os.close(lease)
    row = store.report(apply=True)["runs"][0]
    assert row["reason"] == "interrupted or paused; review required"
    assert not row["removed"]
    assert (store.root / run).is_dir()


@pytest.mark.parametrize("kind", ["symlink", "hardlink", "git", "forged", "custody"])
def test_unsafe_contents_or_identity_survive(store, tmp_path, kind):
    old = completed(store)
    completed(store, age=0)
    outside = tmp_path / "important"
    outside.write_text("preserve")
    root = store.root / old
    if kind == "symlink":
        (root / "link").symlink_to(outside)
    elif kind == "hardlink":
        os.link(outside, root / "link")
    elif kind == "git":
        (root / ".git").write_text("gitdir: elsewhere")
    elif kind == "forged":
        data = json.loads((root / "owner.json").read_text())
        data["location"] = str(tmp_path)
        (root / "owner.json").write_text(json.dumps(data))
    else:
        root.rename(store.root / "saved")
        root.mkdir()
    store.report(apply=True)
    assert root.is_dir()
    assert outside.read_text() == "preserve"


def test_traversal_and_symlink_root_rejected(store, tmp_path):
    for root in (str(store.mount / ".." / "escape"), str(tmp_path)):
        with pytest.raises(ds.StorageError):
            ds.Store(store.config | {"root": root})
    link = store.mount / "alias"
    link.symlink_to(store.root, target_is_directory=True)
    with pytest.raises(ds.StorageError):
        ds.Store(store.config | {"root": str(link)})
    with store.locked() as (fd, registry):
        registry["runs"]["../important"] = [1, 2]
        ds.write_json(fd, ".registry.json", registry)
    assert not store.report(apply=True)["runs"][0]["eligible"]


def test_missing_wrong_volume_block_write_and_cleanup(store, monkeypatch):
    completed(store)
    for identity in ("wrong", None):
        def probe(_):
            if identity is None:
                raise ds.StorageError("not mounted")
            return identity
        monkeypatch.setattr(ds, "mounted_identity", probe)
        for action in (lambda: store.start("test", 1024), lambda: store.report(apply=True)):
            with pytest.raises(ds.StorageError):
                action()


def test_budget_and_retention_do_not_override_protection(store):
    old = completed(store, protected=True)
    completed(store, age=0)
    store.policy["budget_bytes"] = 100
    with pytest.raises(ds.StorageError, match="budget"):
        store.start("test", 1024)
    store.report(apply=True)
    assert (store.root / old).exists()


def test_subprocess_lease_prevents_cleanup(store):
    old = completed(store)
    completed(store, age=0)
    lease = store.root / old / "lease"
    program = "import fcntl,sys; f=open(sys.argv[1],'r+'); fcntl.flock(f,fcntl.LOCK_EX); print('ready',flush=True); sys.stdin.read()"
    proc = subprocess.Popen([sys.executable, "-c", program, str(lease)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    try:
        assert proc.stdout.readline().strip() == "ready"
        row = next(r for r in store.report(apply=True)["runs"] if r["run"] == old)
        assert row["reason"] == "active lease" and not row["removed"]
    finally:
        proc.communicate("")
    assert any(r["removed"] for r in store.report(apply=True)["runs"])


def test_run_logs_bounded_and_paths_with_spaces(store):
    store.policy["log_bytes"] = 100
    command = [sys.executable, "-c", "import os,pathlib; pathlib.Path(os.environ['TMPDIR'],'file').write_text('temp'); print('x'*10000)"]
    assert store.run(command, "test", 1024 ** 2) == 0
    row = store.report()["runs"][0]
    path = Path(row["path"])
    assert row["state"] == "success"
    assert (path / "tmp" / "file").read_text() == "temp"
    assert (path / "diagnostics" / "command.log").stat().st_size == 100


def test_no_adoption_on_configure(store, tmp_path):
    with pytest.raises(FileExistsError):
        ds.configure(tmp_path / "other.json", store.mount, store.root)
    assert store.report()["runs"] == []


def test_real_mount_check_rejects_plain_directory(tmp_path, monkeypatch):
    monkeypatch.setattr(os.path, "ismount", lambda _: False)
    with pytest.raises(ds.StorageError, match="not mounted"):
        ds.mounted_identity(tmp_path)


def test_low_space_blocks_admission_but_allows_cleanup(store):
    old = completed(store)
    completed(store, age=0)
    store.policy["min_free_bytes"] = 10 ** 20
    with pytest.raises(ds.StorageError, match="free space"):
        store.start("test", 1024)
    store.report(apply=True)
    assert not (store.root / old).exists()


def test_internal_symlink_unlinked_without_traversal(store):
    old = completed(store)
    completed(store, age=0)
    path = store.root / old
    (path / "alias").symlink_to(path / "output", target_is_directory=True)
    store.report(apply=True)
    assert not path.exists()


@pytest.mark.parametrize("value", [float("nan"), "yesterday", True])
def test_malformed_lifecycle_is_not_cleanup_authority(store, value):
    old = completed(store)
    completed(store, age=0)
    path = store.root / old / "owner.json"
    record = json.loads(path.read_text())
    record["completed"] = value
    path.write_text(json.dumps(record))
    store.report(apply=True)
    assert path.exists()


def test_failed_command_receipt_and_reservation_overrun(store):
    assert store.run([sys.executable, "-c", "raise SystemExit(3)"], "diagnostics", 1024 ** 2) == 3
    assert store.report()["runs"][0]["state"] == "failed"
    command = [sys.executable, "-c", "import os,pathlib; pathlib.Path(os.environ['TMPDIR'],'large').write_bytes(b'x'*50000)"]
    with pytest.raises(ds.StorageError, match="reservation"):
        store.run(command, "scratch", 10000)
    assert any(r["state"] == "interrupted" and not r["eligible"] for r in store.report(apply=True)["runs"])


def test_live_reservations_are_counted(store):
    store.policy["budget_bytes"] = 30000
    run, lease = store.start("test", 20000)
    try:
        with pytest.raises(ds.StorageError, match="budget"):
            store.start("test", 20000)
        assert (store.root / run).exists()
    finally:
        os.close(lease)


def test_configure_missing_mount_does_not_create_it(tmp_path, monkeypatch):
    missing = tmp_path.resolve() / "unmounted"
    monkeypatch.setattr(os.path, "ismount", lambda _: False)
    with pytest.raises(ds.StorageError):
        ds.configure(tmp_path / "config.json", missing, missing / "shipwright")
    assert not missing.exists()
