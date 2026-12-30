#!/usr/bin/env python3
"""Unified pytest entry for Shipwright test scopes (PRD 054 R17, amendment A1)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

# Bootstrap scripts/ on path before _sw imports.
_scripts = SCRIPT_DIR.parent
if str(_scripts) not in sys.path:
    sys.path.insert(0, str(_scripts))

from _sw.cli import build_parser, run_module_main
from _sw.vendor_paths import bootstrap_vendor_paths, repo_root as sw_repo_root

REPO_ROOT = sw_repo_root()


def run_pytest(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    resolved = root or sw_repo_root()
    # Machine-local storage is shared by linked checkouts through git-common-dir.
    # Existing CI without a local configuration retains its ordinary behavior.
    explicit_storage = os.environ.get("SHIPWRIGHT_STORAGE_CONFIG")
    if os.name == "posix" and not os.environ.get("SHIPWRIGHT_STORAGE_CHILD"):
        from dev_storage import Store, default_config

        config = default_config(resolved)
        if config.exists() or explicit_storage:
            return Store(json.loads(config.read_text())).run(
                [sys.executable, str(Path(__file__).resolve()), "--root", str(resolved),
                 "--", *(argv or ["scripts/unit_tests"])], category="test",
            )
    elif os.name != "posix" and explicit_storage:
        raise ValueError("managed development storage requires POSIX")
    bootstrap_vendor_paths(resolved)
    import pytest

    args = list(argv or [])
    # Manifest-scoped shards pass explicit path args; do not fan out to full unit_tests.
    if not args:
        args = ["scripts/unit_tests"]
    if os.environ.get("SHIPWRIGHT_STORAGE_RUN"):
        output = Path(os.environ["SHIPWRIGHT_STORAGE_RUN"]) / "output"
        if any(a == "--basetemp" or a.startswith("--basetemp=") for a in args):
            raise ValueError("managed tests own --basetemp; use a separate storage run instead")
        args += ["--basetemp", str(output / "pytest-tmp"), "-o", f"cache_dir={output / 'pytest-cache'}"]
    prev = Path.cwd()
    try:
        os.chdir(resolved)
        return int(pytest.main(args))
    finally:
        os.chdir(prev)


def main(cli_argv: list[str] | None = None) -> int:
    parser = build_parser(
        prog="run-pytest",
        description="Invoke vendored pytest against scripts/unit_tests (PRD 054).",
    )
    parser.add_argument(
        "pytest_args",
        nargs=argparse.REMAINDER,
        help="Arguments forwarded to pytest (default: scripts/unit_tests)",
    )
    parser.add_argument("--root", default=str(REPO_ROOT), help="Repository root")
    args = parser.parse_args(cli_argv)
    root = Path(args.root)
    forwarded = args.pytest_args
    if forwarded and forwarded[0] == "--":
        forwarded = forwarded[1:]
    return run_pytest(forwarded or None, root=root)


if __name__ == "__main__":
    run_module_main(main)
