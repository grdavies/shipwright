#!/usr/bin/env python3
"""Python test runner for scripts/test harnesses (R27).

Replaces bash orchestration for fixture suites, .test files, and verify.test integration.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import subprocess
import time
import sys
import uuid
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _sw.cli import build_parser, run_module_main
from _runner_lib import invoke_suite_main, prepare_ephemeral_fixtures
from _sw.vendor_paths import repo_root
from run_pytest import run_pytest

REPO_ROOT = repo_root()


def coverage_enabled(*, flag: bool = False) -> bool:
    if flag:
        return True
    return os.environ.get("SW_COVERAGE", "").strip().lower() in ("1", "true", "yes")


def resolve_coverdir(root: Path, run_id: str | None = None) -> Path:
    rid = run_id or uuid.uuid4().hex[:12]
    coverdir = root / ("." + "cursor") / "sw-coverage" / rid
    coverdir.mkdir(parents=True, exist_ok=True)
    return coverdir


def trace_command(path: Path, *, coverdir: Path) -> list[str]:
    return [
        sys.executable,
        "-m",
        "trace",
        "--count",
        f"--coverdir={coverdir}",
        str(path),
    ]


def run_traced_subprocess(path: Path, *, root: Path, coverdir: Path, env: dict[str, str]) -> int:
    completed = subprocess.run(
        trace_command(path, coverdir=coverdir),
        cwd=str(root),
        env=env,
        shell=False,
    )
    return completed.returncode


def emit_coverage_report(coverdir: Path, *, root: Path) -> None:
    report = root / "scripts" / "coverage_report.py"
    if not report.is_file():
        return
    subprocess.run(
        [sys.executable, str(report), "--coverdir", str(coverdir), "--scripts-root", str(root / "scripts")],
        cwd=str(root),
        check=False,
    )


def discover_tests(root: Path) -> list[Path]:
    return sorted(root.glob("*.test"))


def discover_suites(root: Path) -> list[Path]:
    py = sorted(root.glob("run_*_fixtures.py"))
    sh = sorted(root.glob("run-*-fixtures.sh"))
    return py + sh




def _truthy_env(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in ("1", "true", "yes")


def _suite_env(root: Path, base_env: dict[str, str] | None = None) -> dict[str, str]:
    env = (base_env or os.environ).copy()
    env["ROOT"] = str(root)
    env["SW_REPO_ROOT"] = str(root)
    env["PYTHONPATH"] = os.pathsep.join(
        p for p in (str(root / "scripts" / "test"), str(root / "scripts"), env.get("PYTHONPATH", "")) if p
    )
    if _truthy_env("SW_DELIVER_VERIFY"):
        ephemeral = prepare_ephemeral_fixtures(root)
        env["SW_FIXTURES_EPHEMERAL_ROOT"] = str(ephemeral / "fixtures")
        env["_SW_FIXTURES_EPHEMERAL_DIR"] = str(ephemeral)
    return env


def run_test_file(
    path: Path,
    *,
    root: Path | None = None,
    coverage: bool = False,
    coverdir: Path | None = None,
) -> int:
    root = root or repo_root(path)
    env = _suite_env(root)
    use_coverage = coverage_enabled(flag=coverage)
    active_coverdir = coverdir or (resolve_coverdir(root) if use_coverage else None)

    if use_coverage and active_coverdir is not None:
        return run_traced_subprocess(path, root=root, coverdir=active_coverdir, env=env)

    if path.suffix == ".test" and path.read_text(encoding="utf-8", errors="replace").startswith(
        "#!/usr/bin/env python"
    ):
        completed = subprocess.run(
            [sys.executable, str(path)],
            cwd=str(root),
            env=env,
            shell=False,
        )
        return completed.returncode
    text = path.read_text(encoding="utf-8", errors="replace")
    if text.lstrip().startswith("#!/usr/bin/env bash"):
        body = text
        body = body.replace("#!/usr/bin/env bash", "")
        body = body.replace("set -euo pipefail", "")
        for marker in ('ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"',):
            body = body.replace(marker, f'ROOT="{root}"')
        body = re.sub(
            r'ROOT="[^"]*worktrees/[^"]*"',
            f'ROOT="{root}"',
            body,
        )
        body = body.replace('bash "', f"{sys.executable} ").replace('.test"', '.test"')
        body = body.replace('bash "$ROOT/', f'{sys.executable} "$ROOT/')
        body = body.replace('.sh"', '.py"')
        completed = subprocess.run(
            ["/bin/bash", "-c", body],
            cwd=str(root),
            env=env,
            shell=False,
        )
        return completed.returncode
    completed = subprocess.run(
        [sys.executable, str(path)],
        cwd=str(root),
        env=env,
        shell=False,
    )
    return completed.returncode


def run_suite_module(
    path: Path,
    *,
    root: Path | None = None,
    coverage: bool = False,
    coverdir: Path | None = None,
    suite_args: list[str] | None = None,
) -> int:
    root = root or repo_root(path)
    use_coverage = coverage_enabled(flag=coverage)
    active_coverdir = coverdir or (resolve_coverdir(root) if use_coverage else None)

    if use_coverage and active_coverdir is not None and path.suffix == ".py":
        env = _suite_env(root)
        return run_traced_subprocess(path, root=root, coverdir=active_coverdir, env=env)

    if path.suffix == ".test":
        return run_test_file(path, root=root, coverage=coverage, coverdir=coverdir)

    if path == root / "scripts/test/run_pytest.py":
        # Repeated pytest.main calls retain imports and sys.path from earlier suites.
        return subprocess.run(
            [sys.executable, str(path.resolve()), *(suite_args or [])],
            cwd=root,
            shell=False,
        ).returncode

    if path.suffix == ".py":
        spec = importlib.util.spec_from_file_location(path.stem, path)
        if spec is None or spec.loader is None:
            print(f"FAIL cannot load suite {path}", file=sys.stderr)
            return 1
        mod = importlib.util.module_from_spec(spec)
        sys.modules[path.stem] = mod
        spec.loader.exec_module(mod)
        if hasattr(mod, "main"):
            return invoke_suite_main(mod, suite_args)
        print(f"FAIL suite {path} missing main()", file=sys.stderr)
        return 1
    env = _suite_env(root)
    cmd = ["/bin/bash", str(path)]
    if suite_args:
        cmd.extend(suite_args)
    completed = subprocess.run(cmd, cwd=str(root), env=env, shell=False)
    return completed.returncode


def load_manifest(root: Path) -> list[dict]:
    manifest = root / "core/sw-reference/pr-test-plan.manifest.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    return list(data.get("fixtures") or [])




def load_workflow_config(root: Path) -> dict:
    from shipwright_paths import load_workflow_config as _load_workflow_config

    return _load_workflow_config(root)
def verify_watchdog_budget_seconds(root: Path) -> float | None:
    """Wall-clock budget for full verify manifest loop (PRD 055 R31)."""
    env_raw = os.environ.get("SW_VERIFY_WATCHDOG_MINUTES", "").strip()
    if env_raw:
        try:
            return max(0.1, float(env_raw) * 60.0)
        except ValueError:
            pass
    cfg = load_workflow_config(root).get("verify") or {}
    watchdog = cfg.get("watchdog") or {}
    raw = watchdog.get("maxMinutes")
    if raw is None:
        return None
    try:
        return max(0.1, float(raw) * 60.0)
    except (TypeError, ValueError):
        return None


def build_verify_watchdog_halt(
    root: Path,
    *,
    last_suite_id: str,
    elapsed_seconds: float,
    budget_seconds: float,
) -> dict:
    budget_minutes = budget_seconds / 60.0
    return {
        "verdict": "fail",
        "halt": "verify-watchdog-exhausted",
        "lastSuiteId": last_suite_id,
        "elapsedSeconds": round(elapsed_seconds, 1),
        "budgetMinutes": budget_minutes,
        "resumeCommand": (
            "PYTHONPATH=scripts python3 scripts/test/_runner.py verify --scope full"
            f"  # resume after {last_suite_id}"
        ),
    }


def emit_verify_watchdog_halt(root: Path, report: dict) -> int:
    print(json.dumps(report, indent=2))
    out = root / ("." + "cursor") / "sw-verify-watchdog-halt.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 1


def run_manifest(root: Path, *, coverage: bool = False, coverdir: Path | None = None) -> int:
    use_coverage = coverage_enabled(flag=coverage)
    active_coverdir = coverdir or (resolve_coverdir(root) if use_coverage else None)
    failures = 0
    entries = load_manifest(root)
    # Multiple registry labels can refer to one identical pytest invocation.
    # Retain its first label and result, including failures, for this run only.
    results: dict[tuple[str, tuple[str, ...]], tuple[str, int]] = {}
    budget_seconds = verify_watchdog_budget_seconds(root)
    started = time.monotonic()
    for entry in entries:
        suite_id = str(entry.get("id") or "unknown")
        if budget_seconds is not None:
            elapsed = time.monotonic() - started
            if elapsed >= budget_seconds:
                return emit_verify_watchdog_halt(
                    root,
                    build_verify_watchdog_halt(
                        root,
                        last_suite_id=suite_id,
                        elapsed_seconds=elapsed,
                        budget_seconds=budget_seconds,
                    ),
                )
        script = entry.get("script", "")
        rel = script.replace(".sh", ".py")
        path = root / rel
        if not path.is_file() and (root / script).is_file():
            path = root / script
        if not path.is_file():
            print(f"FAIL manifest/{suite_id}: missing {rel}")
            failures += 1
            continue
        print(f"==> pr-test-plan/{suite_id}: {path.relative_to(root)}")
        suite_started = time.monotonic()
        entry_args = entry.get("args")
        suite_args = list(entry_args) if isinstance(entry_args, list) else []
        key = None
        if (
            not use_coverage
            and script == "scripts/test/run_pytest.py"
            and suite_args
            and all(isinstance(arg, str) for arg in suite_args)
            and entry.get("classification") in ("required", "advisory")
        ):
            key = (entry["classification"], tuple(suite_args))
        if key is not None and key in results:
            origin, ec = results[key]
            print(f"    suite {suite_id} shares pytest invocation with {origin} (exit {ec})")
        else:
            ec = run_suite_module(
                path,
                root=root,
                coverage=use_coverage,
                coverdir=active_coverdir,
                suite_args=suite_args,
            )
            if key is not None:
                results[key] = (suite_id, ec)
        suite_elapsed = time.monotonic() - suite_started
        print(f"    suite {suite_id} elapsed {suite_elapsed:.1f}s")
        if ec != 0:
            failures += 1
    if use_coverage and active_coverdir is not None:
        emit_coverage_report(active_coverdir, root=root)
    if failures:
        print(f"FAIL pr-test-plan-manifest: {failures} suite(s) failed")
        return 1
    print(f"OK  pr-test-plan-manifest: all {len(entries)} fixtures passed")
    return 0


def _resolve_scope() -> str:
    import os

    explicit = os.environ.get("SW_TEST_SCOPE", "").strip().lower()
    if explicit in {"fast", "phase", "full", "resilience"}:
        return explicit
    return "full"


RESILIENCE_PYTEST_PATH = "scripts/unit_tests/resilience"
EVAL_CORPUS_SCRIPT = "scripts/eval_corpus.py"


def run_eval_corpus(
    root: Path,
    *,
    argv: list[str] | None = None,
) -> int:
    """Run deterministic external-consumer eval corpus (PRD 333 R1/R14)."""
    script = root / EVAL_CORPUS_SCRIPT
    if not script.is_file():
        print(f"FAIL missing eval corpus script: {script}", file=sys.stderr)
        return 1
    env = _suite_env(root)
    cmd = [sys.executable, str(script), *(argv or ["run"])]
    completed = subprocess.run(cmd, cwd=str(root), env=env, shell=False)
    return completed.returncode


def run_pytest_scope(
    root: Path,
    *,
    scope: str | None = None,
    pytest_args: list[str] | None = None,
    changed_paths: list[str] | None = None,
) -> int:
    """Dispatch vendored pytest by tier (PRD 054 R4/R17)."""
    import test_scope as ts

    resolved_root = root if (root / "scripts" / "unit_tests").is_dir() else repo_root()
    effective_scope = (scope or _resolve_scope()).lower()
    paths = changed_paths
    if paths is None:
        paths = ts.resolve_changed_paths(resolved_root, None)
    plan = ts.build_plan(paths, scope=effective_scope, root=resolved_root)
    for advisory in plan.get("advisories") or []:
        print(f"ADVISORY test-scope: {advisory}")
    final_args = list(plan.get("pytestArgs") or ["scripts/unit_tests"])
    if pytest_args:
        final_args.extend(pytest_args)
    return run_pytest(final_args, root=resolved_root)


def run_resilience_verify(root: Path, *, coverage: bool = False, coverdir: Path | None = None) -> int:
    """Run resilience harness pytest slice (PRD 323 R22)."""
    use_coverage = coverage_enabled(flag=coverage)
    active_coverdir = coverdir or (resolve_coverdir(root) if use_coverage else None)
    os.environ["SW_TEST_SCOPE"] = "resilience"
    ec = run_pytest(
        [RESILIENCE_PYTEST_PATH],
        root=root if (root / "scripts" / "unit_tests").is_dir() else repo_root(),
    )
    if use_coverage and active_coverdir is not None:
        emit_coverage_report(active_coverdir, root=root)
    return ec


def run_verify(
    root: Path,
    *,
    coverage: bool = False,
    coverdir: Path | None = None,
    scope: str = "full",
) -> int:
    """Run pytest collection plus pr-test-plan manifest (PRD 054 R17/R18)."""
    if scope == "resilience":
        return run_resilience_verify(root, coverage=coverage, coverdir=coverdir)
    use_coverage = coverage_enabled(flag=coverage)
    active_coverdir = coverdir or (resolve_coverdir(root) if use_coverage else None)
    os.environ["SW_TEST_SCOPE"] = scope
    ec = run_pytest_scope(root, scope=scope)
    if ec != 0:
        if use_coverage and active_coverdir is not None:
            emit_coverage_report(active_coverdir, root=root)
        return ec
    if scope in {"fast", "phase"}:
        if use_coverage and active_coverdir is not None:
            emit_coverage_report(active_coverdir, root=root)
        return 0
    result = run_manifest(root, coverage=use_coverage, coverdir=active_coverdir)
    if use_coverage and active_coverdir is not None:
        emit_coverage_report(active_coverdir, root=root)
    return result


def cmd_list(args: argparse.Namespace) -> int:
    root = Path(args.root or REPO_ROOT)
    tests = discover_tests(SCRIPT_DIR)
    suites = [p for p in discover_suites(SCRIPT_DIR) if p.suffix == ".py"]
    print(json.dumps({"tests": [p.name for p in tests], "suites": [p.name for p in suites]}, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser(
        prog="test-runner",
        description="Python test harness runner (R27). Coverage mode is opt-in via --coverage or SW_COVERAGE=1; informational baseline only — no CI threshold gate.",
    )
    parser.add_argument("--root", default=str(REPO_ROOT))
    parser.add_argument(
        "--coverage",
        action="store_true",
        help="Run subprocess suites via python -m trace --count (informational baseline; no CI gate)",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_test = sub.add_parser("run-test", help="Run one .test file")
    p_test.add_argument("path")

    p_suite = sub.add_parser("run-suite", help="Run one fixture suite module")
    p_suite.add_argument("path")

    sub.add_parser("run-manifest", help="Run pr-test-plan manifest fixtures")
    p_verify = sub.add_parser("verify", help="Run verify.test bundle")
    p_verify.add_argument("--scope", default=None, choices=["fast", "phase", "full", "resilience"])
    sub.add_parser("list", help="List discoverable tests")

    p_pytest = sub.add_parser("run-pytest", help="Run vendored pytest with scope dispatch")
    p_pytest.add_argument("--scope", default="full", choices=["fast", "phase", "full"])
    p_pytest.add_argument("pytest_args", nargs=argparse.REMAINDER)

    p_eval_corpus = sub.add_parser(
        "run-eval-corpus",
        help="Run deterministic external-consumer eval corpus",
    )
    p_eval_corpus.add_argument("eval_corpus_args", nargs=argparse.REMAINDER)

    sub.add_parser("run-all-tests", help="Run all .test files")

    p_report = sub.add_parser("coverage-report", help="Print coverage summary from a trace coverdir")
    p_report.add_argument("--coverdir", required=True)

    args = parser.parse_args(argv)
    root = Path(args.root)
    coverage = coverage_enabled(flag=getattr(args, "coverage", False))

    if args.cmd == "run-test":
        return run_test_file(Path(args.path), root=root, coverage=coverage)
    if args.cmd == "run-suite":
        return run_suite_module(Path(args.path), root=root, coverage=coverage)
    if args.cmd == "run-manifest":
        return run_manifest(root, coverage=coverage)
    if args.cmd == "verify":
        scope = args.scope or _resolve_scope()
        if scope == "resilience":
            return run_resilience_verify(root, coverage=coverage)
        if scope in {"fast", "phase"}:
            return run_pytest_scope(root, scope=scope)
        return run_verify(root, coverage=coverage, scope=scope)
    if args.cmd == "run-pytest":
        forwarded = args.pytest_args
        if forwarded and forwarded[0] == "--":
            forwarded = forwarded[1:]
        return run_pytest_scope(root, scope=args.scope, pytest_args=forwarded or None)
    if args.cmd == "run-eval-corpus":
        forwarded = list(getattr(args, "eval_corpus_args", None) or [])
        if forwarded and forwarded[0] == "--":
            forwarded = forwarded[1:]
        return run_eval_corpus(root, argv=forwarded or None)
    if args.cmd == "list":
        return cmd_list(args)
    if args.cmd == "run-all-tests":
        failures = 0
        for test in discover_tests(SCRIPT_DIR):
            if run_test_file(test, root=root, coverage=coverage) != 0:
                failures += 1
        return 1 if failures else 0
    if args.cmd == "coverage-report":
        print_report(Path(args.coverdir), scripts_root=(root / "scripts").resolve())
        return 0
    return 2


if __name__ == "__main__":
    run_module_main(main)
