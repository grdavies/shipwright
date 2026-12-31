#!/usr/bin/env python3
"""Managed Shipwright source setup, tests and development zipapp packaging."""
import argparse
import json
from pathlib import Path
import sys

from dev_storage import Store, StorageError, default_config


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("setup", "test", "build", "release"))
    parser.add_argument("args", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    try:
        store = Store(json.loads(default_config().read_text()))
        if args.action == "setup":
            print(json.dumps(store.check(write=True, expected=store.policy["operation_bytes"]), indent=2))
            return 0  # vendored tests and stdlib runtime: no duplicate install
        extra = args.args[1:] if args.args[:1] == ["--"] else args.args
        if args.action == "test":
            command = [sys.executable, str(root / "scripts/test/run_pytest.py"), "--root", str(root), "--", *(extra or ["scripts/test/storage", "-q"])]
            category = "test"
        else:
            if extra:
                raise StorageError("build/release output is owned by the storage helper; no extra options")
            command = [sys.executable, str(root / "scripts/build_zipapp.py"), "--root", str(root), "build", "--dest", "{output}"]
            category = "release" if args.action == "release" else "build"
        return store.run(command, category=category)
    except (OSError, ValueError, StorageError) as exc:
        print(f"development storage: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
