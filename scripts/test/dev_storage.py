#!/usr/bin/env python3
"""Source-only storage lifecycle; POSIX, stdlib, no legacy adoption or Git deletion."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import fcntl
import json
import math
import os
from pathlib import Path
import plistlib
import stat
import subprocess
import sys
import threading
import time
import uuid

PROJECT = "shipwright-source"
GIB = 1024 ** 3
DEFAULTS = dict(retention_days=7, min_free_bytes=5 * GIB, budget_bytes=20 * GIB,
                operation_bytes=GIB, log_bytes=8 * 1024 ** 2, max_runs=1000)
CATEGORIES = ("scratch", "test", "build", "release", "diagnostics")
DIR_FLAGS = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


class StorageError(RuntimeError):
    pass


def canonical(path):
    path = Path(path)
    if not path.is_absolute() or ".." in path.parts or path != path.resolve():
        raise StorageError(f"absolute canonical path without symlinks required: {path}")
    return path


@contextmanager
def directory(path):
    path = canonical(path)
    fd = os.open("/", DIR_FLAGS)
    try:
        for part in path.parts[1:]:
            new = os.open(part, DIR_FLAGS, dir_fd=fd)
            os.close(fd)
            fd = new
        yield fd
    finally:
        os.close(fd)


def read_json(fd, name):
    f = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=fd)
    with os.fdopen(f) as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise StorageError("metadata must be a regular file")
        return json.load(stream)


def write_json(fd, name, value):
    tmp = ".write-" + uuid.uuid4().hex
    f = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd)
    with os.fdopen(f, "w") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.rename(tmp, name, src_dir_fd=fd, dst_dir_fd=fd)
    os.fsync(fd)


def mounted_identity(mount):
    if not mount.is_dir() or not os.path.ismount(mount):
        raise StorageError(f"required volume is not mounted: {mount}")
    if sys.platform == "darwin":
        proc = subprocess.run(["diskutil", "info", "-plist", str(mount)], capture_output=True)
        if proc.returncode:
            raise StorageError("diskutil cannot verify volume identity; no fallback")
        info = plistlib.loads(proc.stdout)
        if info.get("MountPoint") != str(mount) or not info.get("Writable"):
            raise StorageError("volume mount or writability mismatch")
        identity = info.get("VolumeUUID")
    elif sys.platform.startswith("linux"):
        proc = subprocess.run(["findmnt", "-n", "-o", "UUID", "--mountpoint", str(mount)],
                              capture_output=True, text=True)
        identity = proc.stdout.strip() if proc.returncode == 0 else None
    else:
        raise StorageError("volume UUID verification unsupported on this platform")
    if not identity:
        raise StorageError("mounted volume has no verifiable UUID")
    return identity


def internal_link(fd, name, anchor, relative):
    if anchor is None:
        return False
    target = Path(os.readlink(name, dir_fd=fd))
    target = target if target.is_absolute() else anchor / relative / target
    resolved = target.resolve()
    return resolved == anchor or anchor in resolved.parents


def usage(fd, anchor=None, relative=Path()):
    """Do not traverse links or mounts. Flag repositories and hardlinks for preservation."""
    logical = allocated = 0
    unsafe = False
    device = os.fstat(fd).st_dev
    for name in os.listdir(fd):
        try:
            s = os.stat(name, dir_fd=fd, follow_symlinks=False)
            if name == ".git" or s.st_dev != device:
                unsafe = True
            elif stat.S_ISLNK(s.st_mode):
                unsafe |= not internal_link(fd, name, anchor, relative)
            elif stat.S_ISDIR(s.st_mode):
                child = os.open(name, DIR_FLAGS, dir_fd=fd)
                try:
                    a, b, c = usage(child, anchor, relative / name)
                    logical += a
                    allocated += b
                    unsafe |= c
                finally:
                    os.close(child)
            elif stat.S_ISREG(s.st_mode):
                logical += s.st_size
                allocated += s.st_blocks * 512
                unsafe |= s.st_nlink != 1
            else:
                unsafe = True
        except FileNotFoundError:
            unsafe = True  # concurrent writer: never establishes cleanup eligibility
    return logical, allocated, unsafe


def remove_contents(fd, anchor, relative=Path()):
    """Descriptor-relative deletion; never traverse a swapped symlink."""
    for name in os.listdir(fd):
        s = os.stat(name, dir_fd=fd, follow_symlinks=False)
        if name == ".git":
            raise StorageError("repository appeared during cleanup")
        if stat.S_ISDIR(s.st_mode):
            child = os.open(name, DIR_FLAGS, dir_fd=fd)
            try:
                if os.fstat(child).st_dev != os.fstat(fd).st_dev:
                    raise StorageError("nested mount appeared during cleanup")
                remove_contents(child, anchor, relative / name)
            finally:
                os.close(child)
            os.rmdir(name, dir_fd=fd)
        elif ((stat.S_ISREG(s.st_mode) and s.st_nlink == 1)
              or (stat.S_ISLNK(s.st_mode) and internal_link(fd, name, anchor, relative))):
            os.unlink(name, dir_fd=fd)
        else:
            raise StorageError("unexpected link or special file during cleanup")


def default_config(repo: Path | None = None) -> Path:
    if os.environ.get("SHIPWRIGHT_STORAGE_CONFIG"):
        return Path(os.environ["SHIPWRIGHT_STORAGE_CONFIG"])
    repo = (repo or Path(__file__).resolve().parents[2]).resolve()
    proc = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), "rev-parse",
                           "--path-format=absolute", "--git-common-dir"], capture_output=True, text=True)
    if proc.returncode == 0:
        repo = Path(proc.stdout.strip()).parent
    return repo / ".shipwright" / "dev-storage.json"


class Store:
    def __init__(self, config):
        self.config = dict(config)
        if config.get("project") != PROJECT:
            raise StorageError("wrong project identity")
        self.root, self.mount = canonical(config["root"]), canonical(config["mount"])
        if self.root == self.mount or self.mount not in self.root.parents:
            raise StorageError("root must be strictly inside the approved volume")
        self.policy = DEFAULTS | config.get("policy", {})
        if any(type(v) is not int or v <= 0 for v in self.policy.values()):
            raise StorageError("policy values must be positive integers")

    def check(self, write=False, expected=0):
        actual = mounted_identity(self.mount)
        if actual != self.config["volume_uuid"]:
            raise StorageError("wrong volume UUID; refusing operation")
        with directory(self.root) as fd:
            if os.fstat(fd).st_dev != self.mount.stat().st_dev:
                raise StorageError("root is on a different mounted filesystem")
            if not os.access(self.root, os.W_OK):
                raise StorageError("storage root is not writable")
            fs = os.fstatvfs(fd)
            free = fs.f_bavail * fs.f_frsize
            if write and free < self.policy["min_free_bytes"] + expected:
                raise StorageError("insufficient free space including operation reservation")
        return dict(root=str(self.root), mount=str(self.mount), volume_uuid=actual,
                    free_bytes=free, policy=self.policy)

    @contextmanager
    def locked(self):
        self.check()
        with directory(self.root) as fd:
            lock = os.open(".lock", os.O_RDWR | os.O_NOFOLLOW, dir_fd=fd)
            try:
                fcntl.flock(lock, fcntl.LOCK_EX)
                a, b = os.fstat(fd), self.root.stat()
                if (a.st_dev, a.st_ino) != (b.st_dev, b.st_ino):
                    raise StorageError("root changed during lock acquisition")
                registry = read_json(fd, ".registry.json")
                if registry.get("project") != PROJECT or registry.get("root") != str(self.root):
                    raise StorageError("root ownership mismatch")
                yield fd, registry
            finally:
                os.close(lock)

    @contextmanager
    def record(self, fd, run_id, entry):
        if not isinstance(run_id, str) or len(run_id) != 32 or any(c not in "0123456789abcdef" for c in run_id):
            raise StorageError("invalid run identity")
        child = os.open(run_id, DIR_FLAGS, dir_fd=fd)
        try:
            s = os.fstat(child)
            if [s.st_dev, s.st_ino] != entry:
                raise StorageError("run custody changed")
            record = read_json(child, "owner.json")
            if (record.get("project") != PROJECT or record.get("run") != run_id
                    or record.get("location") != str(self.root / run_id)
                    or record.get("category") not in CATEGORIES):
                raise StorageError("invalid run ownership")
            if (type(record.get("protected")) is not bool
                    or record.get("state") not in ("running", "paused", "interrupted", "success", "failed")
                    or any(type(record.get(k)) is not int or record[k] <= 0
                           for k in ("reserved_bytes", "retention_days"))
                    or any(type(record.get(k)) not in (float, int) or not math.isfinite(record[k])
                           for k in ("started",))
                    or (record.get("completed") is not None
                        and (type(record["completed"]) not in (float, int) or not math.isfinite(record["completed"])))):
                raise StorageError("invalid lifecycle receipt")
            yield child, record
        finally:
            os.close(child)

    def rows(self, fd, registry):
        if len(registry["runs"]) > self.policy["max_runs"]:
            raise StorageError("run inventory exceeds bounded scan; review policy")
        rows = []
        for run_id, entry in registry["runs"].items():
            row = dict(run=run_id, path=str(self.root / run_id), eligible=False)
            try:
                with self.record(fd, run_id, entry) as (child, record):
                    logical, allocated, unsafe = usage(child, self.root / run_id)
                    lease = os.open("lease", os.O_RDWR | os.O_NOFOLLOW, dir_fd=child)
                    try:
                        try:
                            fcntl.flock(lease, fcntl.LOCK_EX | fcntl.LOCK_NB)
                            active = False
                        except BlockingIOError:
                            active = True
                    finally:
                        os.close(lease)
                    row.update(record, logical_bytes=logical, allocated_bytes=allocated, active=active)
                    reason = ("active lease" if active else
                              "protected" if record.get("protected") else
                              "unsafe contents" if unsafe else
                              "interrupted or paused; review required" if record.get("state") not in ("success", "failed") else
                              "incomplete receipt" if not isinstance(record.get("completed"), (int, float)) else
                              "retention period" if time.time() - record["completed"] < max(self.policy["retention_days"], record["retention_days"]) * 86400 else
                              "expired completed output")
                    row.update(reason=reason, eligible=reason == "expired completed output")
            except (OSError, ValueError, TypeError, KeyError, StorageError) as exc:
                row["reason"] = "uncertain ownership: " + str(exc)
            rows.append(row)
        for category in CATEGORIES:
            for state in ("success", "failed"):
                done = [r for r in rows if r.get("category") == category and r.get("state") == state
                        and isinstance(r.get("completed"), (int, float))]
                if done:
                    latest = max(done, key=lambda r: (r["completed"], r["run"]))
                    if latest["eligible"]:
                        latest.update(eligible=False, reason="latest " + state + " " + category)
        return rows

    def report(self, apply=False, only=None):
        info = self.check()
        with self.locked() as (fd, registry):
            rows = self.rows(fd, registry)
            for row in rows:
                row["removed"] = False
                if apply and row["eligible"] and (only is None or row["run"] == only):
                    self.check()
                    fresh = next(r for r in self.rows(fd, registry) if r["run"] == row["run"])
                    if not fresh["eligible"]:
                        continue
                    with self.record(fd, row["run"], registry["runs"][row["run"]]) as (child, _):
                        lease = os.open("lease", os.O_RDWR | os.O_NOFOLLOW, dir_fd=child)
                        try:
                            fcntl.flock(lease, fcntl.LOCK_EX | fcntl.LOCK_NB)
                            remove_contents(child, self.root / row["run"])
                            os.rmdir(row["run"], dir_fd=fd)
                        finally:
                            os.close(lease)
                    del registry["runs"][row["run"]]
                    write_json(fd, ".registry.json", registry)
                    row["removed"] = True
            known = set(registry["runs"]) | {".lock", ".registry.json", "cache"}
            info.update(runs=rows, unmanaged=sorted(set(os.listdir(fd)) - known),
                        eligible_allocated_bytes=sum(r.get("allocated_bytes", 0) for r in rows if r["eligible"]),
                        usage=dict(zip(("logical_bytes", "allocated_bytes", "unsafe_contents"), usage(fd, self.root))))
        return info

    def protect(self, run_id):
        with self.locked() as (fd, registry):
            with self.record(fd, run_id, registry["runs"][run_id]) as (child, record):
                record["protected"] = True
                write_json(child, "owner.json", record)

    def start(self, category, expected, preserve=False):
        if category not in CATEGORIES or type(expected) is not int or expected <= 0:
            raise StorageError("valid category and positive reservation required")
        self.check(write=True, expected=expected)
        with self.locked() as (fd, registry):
            self.check(write=True, expected=expected)
            if len(registry["runs"]) >= self.policy["max_runs"]:
                raise StorageError("run limit reached; inspect completed runs")
            used = usage(fd)[0]
            rows = self.rows(fd, registry)
            if any(r["reason"].startswith("uncertain") for r in rows):
                raise StorageError("uncertain run accounting; review required")
            reserved = sum(r.get("reserved_bytes", 0) for r in rows if r.get("state") not in ("success", "failed"))
            if used + reserved + expected > self.policy["budget_bytes"]:
                raise StorageError("project storage budget exhausted; no automatic deletion")
            run_id = uuid.uuid4().hex
            os.mkdir(run_id, 0o700, dir_fd=fd)
            child = os.open(run_id, DIR_FLAGS, dir_fd=fd)
            try:
                lease = os.open("lease", os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600, dir_fd=child)
                fcntl.flock(lease, fcntl.LOCK_EX)
                record = dict(project=PROJECT, run=run_id, category=category,
                              location=str(self.root / run_id), started=time.time(), completed=None,
                              state="running", protected=preserve or category == "release",
                              retention_days=self.policy["retention_days"], reserved_bytes=expected)
                write_json(child, "owner.json", record)
                for name in ("tmp", "output", "diagnostics"):
                    os.mkdir(name, 0o700, dir_fd=child)
                s = os.fstat(child)
                registry["runs"][run_id] = [s.st_dev, s.st_ino]
                write_json(fd, ".registry.json", registry)
            finally:
                os.close(child)
        return run_id, lease

    def finish(self, run_id, code, state=None):
        with self.locked() as (fd, registry):
            with self.record(fd, run_id, registry["runs"][run_id]) as (child, record):
                record.update(completed=time.time(), state=state or ("success" if code == 0 else "failed"), exit_code=code)
                write_json(child, "owner.json", record)
                return dict(path=str(self.root / run_id), state=record["state"], logical_bytes=usage(child)[0])

    def monitor(self, path, expected):
        with directory(path) as fd:
            if usage(fd)[0] > expected:
                raise StorageError("operation exceeded reservation; preserved for review")
        with directory(self.root) as fd:
            fs = os.fstatvfs(fd)
            if fs.f_bavail * fs.f_frsize < self.policy["min_free_bytes"]:
                raise StorageError("free-space floor reached; preserved for review")
            if usage(fd)[0] > self.policy["budget_bytes"]:
                raise StorageError("project budget reached; preserved for review")

    def run(self, command, category="scratch", expected=None, preserve=False):
        expected = expected or self.policy["operation_bytes"]
        run_id, lease = self.start(category, expected, preserve)
        path = self.root / run_id
        env = os.environ.copy()
        env.update(TMPDIR=str(path / "tmp"), TMP=str(path / "tmp"), TEMP=str(path / "tmp"),
                   SHIPWRIGHT_STORAGE_RUN=str(path), SHIPWRIGHT_STORAGE_CHILD="1",
                   PYTHONDONTWRITEBYTECODE="1", PIP_CACHE_DIR=str(self.root / "cache" / "pip"),
                   UV_CACHE_DIR=str(self.root / "cache" / "uv"))
        command = [s.replace("{output}", str(path / "output")) for s in command]
        code, state, proc = 1, "interrupted", None
        errors = []
        truncated = [False]
        try:
            proc = subprocess.Popen(command, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    pass_fds=(lease,), start_new_session=True)
            def drain():
                try:
                    left = self.policy["log_bytes"]
                    with proc.stdout as output, (path / "diagnostics" / "command.log").open("xb") as log:
                        while chunk := output.read(65536):
                            truncated[0] |= len(chunk) > left
                            if left:
                                log.write(chunk[:left])
                                left -= min(left, len(chunk))
                except Exception as exc:
                    errors.append(exc)
            reader = threading.Thread(target=drain, daemon=True)
            reader.start()
            while proc.poll() is None:
                time.sleep(0.25)
                self.monitor(path, expected)
                if errors:
                    raise StorageError("diagnostic capture failed")
            code = proc.wait()
            reader.join(timeout=2)
            if reader.is_alive() or errors:
                raise StorageError("output incomplete or background work present; review required")
            proc.stdout.close()
            try:
                os.killpg(proc.pid, 0)
            except ProcessLookupError:
                pass
            else:
                raise StorageError("background process group remains; preserved for review")
            self.monitor(path, expected)
            state = "success" if code == 0 else "failed"
        finally:
            if proc is not None and proc.poll() is None:
                import signal
                os.killpg(proc.pid, signal.SIGTERM)
                try:
                    proc.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
            try:
                with self.locked() as (fd, registry):
                    with self.record(fd, run_id, registry["runs"][run_id]) as (child, record):
                        record["log_truncated"] = truncated[0]
                        write_json(child, "owner.json", record)
                print(json.dumps(self.finish(run_id, code, state)), file=sys.stderr)
            finally:
                os.close(lease)
        return code


def configure(path, mount, root):
    if path.exists():
        raise StorageError("configuration already exists; refusing overwrite")
    mount, root = canonical(mount), canonical(root)
    config = dict(project=PROJECT, mount=str(mount), root=str(root), volume_uuid=mounted_identity(mount), policy=DEFAULTS)
    store = Store(config)
    # Never create mount ancestors, reuse old output, or adopt a preexisting root.
    with directory(root.parent) as parent:
        if os.fstat(parent).st_dev != mount.stat().st_dev:
            raise StorageError("root parent is not on the required volume")
        fs = os.fstatvfs(parent)
        if fs.f_bavail * fs.f_frsize < DEFAULTS["min_free_bytes"]:
            raise StorageError("insufficient free space for configuration")
        os.mkdir(root.name, 0o700, dir_fd=parent)
    with directory(root) as fd:
        lock = os.open(".lock", os.O_RDWR | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=fd)
        os.close(lock)
        os.mkdir("cache", 0o700, dir_fd=fd)
        write_json(fd, ".registry.json", dict(project=PROJECT, root=str(root), runs={}))
    store.check(write=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    f = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(f, "w") as stream:
        json.dump(config, stream, indent=2)
        stream.write("\n")
    return config


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=default_config())
    sub = parser.add_subparsers(dest="action", required=True)
    init = sub.add_parser("configure")
    init.add_argument("--mount", required=True)
    init.add_argument("--root", required=True)
    sub.add_parser("report")
    sub.add_parser("check")
    stale = sub.add_parser("stale")
    stale.add_argument("--limit", type=int, default=50)
    clean = sub.add_parser("cleanup")
    clean.add_argument("--apply", action="store_true")
    clean.add_argument("--run", help="limit apply to one run id")
    protect = sub.add_parser("protect")
    protect.add_argument("run")
    run = sub.add_parser("run")
    run.add_argument("--category", choices=CATEGORIES, default="scratch")
    run.add_argument("--expected-bytes", type=int)
    run.add_argument("--preserve", action="store_true")
    run.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    try:
        if args.action == "configure":
            result = configure(args.config, args.mount, args.root)
        else:
            store = Store(json.loads(args.config.read_text()))
            if args.action == "run":
                command = args.command[1:] if args.command[:1] == ["--"] else args.command
                if not command or (args.expected_bytes is not None and args.expected_bytes <= 0):
                    raise StorageError("command and positive reservation required")
                return store.run(command, args.category, args.expected_bytes, args.preserve)
            if args.action == "check":
                result = store.check(write=True, expected=store.policy["operation_bytes"])
            elif args.action == "protect":
                store.protect(args.run)
                result = {"protected": args.run}
            else:
                result = store.report(apply=args.action == "cleanup" and args.apply,
                                      only=args.run if args.action == "cleanup" else None)
                if args.action == "stale":
                    result["runs"] = [r for r in result["runs"] if r.get("state") not in ("success", "failed")][:max(0, args.limit)]
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, KeyError, StorageError) as exc:
        print(f"storage: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
