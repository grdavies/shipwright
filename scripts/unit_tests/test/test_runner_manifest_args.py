"""Manifest entry.args forwarding fixtures (PRD 073 phase 3)."""

from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path

import pytest


def _load_runner_lib(repo_root: Path):
    path = repo_root / "scripts" / "test" / "_runner_lib.py"
    spec = importlib.util.spec_from_file_location("runner_lib_mod", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["runner_lib_mod"] = mod
    spec.loader.exec_module(mod)
    return mod


def _load_runner(repo_root: Path):
    path = repo_root / "scripts" / "test" / "_runner.py"
    spec = importlib.util.spec_from_file_location("test_runner_mod", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["test_runner_mod"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_invoke_suite_main_zero_arg_main(repo_root: Path) -> None:
    runner_lib = _load_runner_lib(repo_root)
    mod = types.ModuleType("zero_arg_suite")

    def main() -> int:
        mod.called_with = None
        return 0

    mod.main = main
    assert runner_lib.invoke_suite_main(mod) == 0
    assert mod.called_with is None


def test_invoke_suite_main_forwards_argv(repo_root: Path) -> None:
    runner_lib = _load_runner_lib(repo_root)
    mod = types.ModuleType("argv_suite")

    def main(argv: list[str]) -> int:
        mod.received = list(argv)
        return 0

    mod.main = main
    forwarded = ["scripts/unit_tests/capability", "-q"]
    assert runner_lib.invoke_suite_main(mod, forwarded) == 0
    assert mod.received == forwarded


def test_run_manifest_forwards_entry_args(
    repo_root: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    runner = _load_runner(repo_root)
    captured: list[list[str] | None] = []

    manifest = [
        {
            "id": "scoped-pytest",
            "script": "scripts/test/run_pytest.py",
            "args": ["scripts/unit_tests/capability", "-q"],
        }
    ]

    def fake_manifest(_root: Path):
        return manifest

    def fake_suite(_path, *, suite_args=None, **_kwargs):
        captured.append(list(suite_args or []))
        return 0

    monkeypatch.setattr(runner, "load_manifest", fake_manifest)
    monkeypatch.setattr(runner, "run_suite_module", fake_suite)

    assert runner.run_manifest(repo_root) == 0
    assert captured == [["scripts/unit_tests/capability", "-q"]]


def test_run_pytest_no_default_when_args_present(
    repo_root: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    run_pytest_path = repo_root / "scripts" / "test" / "run_pytest.py"
    spec = importlib.util.spec_from_file_location("run_pytest_mod", run_pytest_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["run_pytest_mod"] = mod
    spec.loader.exec_module(mod)

    observed: list[list[str]] = []

    def fake_pytest_main(args: list[str]) -> int:
        observed.append(list(args))
        return 0

    import pytest as pytest_mod

    monkeypatch.setattr(pytest_mod, "main", fake_pytest_main)

    scoped = ["scripts/unit_tests/capability", "-q"]
    assert mod.run_pytest(scoped, root=repo_root) == 0
    assert observed == [scoped]
    assert "scripts/unit_tests" not in observed[0]


@pytest.mark.parametrize("result", [0, 1])
def test_manifest_identical_pytest_labels_report_one_result_per_run(
    repo_root: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], result: int
) -> None:
    runner = _load_runner(repo_root)
    monkeypatch.delenv("SW_COVERAGE", raising=False)
    base = {"script": "scripts/test/run_pytest.py", "args": ["example", "-q"], "classification": "required"}
    manifest = [
        dict(base, id="first"),
        dict(base, id="other", args=["example", "-v"]),
        dict(base, id="again"),
        dict(base, id="different-class", classification="advisory"),
    ]
    calls = []

    def suite(_path, *, suite_args, **_kwargs):
        calls.append(suite_args)
        return result if len(calls) == 1 else 0

    monkeypatch.setattr(runner, "load_manifest", lambda _: manifest)
    monkeypatch.setattr(runner, "run_suite_module", suite)
    for _ in range(2):
        calls.clear()
        assert runner.run_manifest(repo_root) == result
        assert calls == [["example", "-q"], ["example", "-v"], ["example", "-q"]]
        output = capsys.readouterr().out
        assert f"again shares pytest invocation with first (exit {result})" in output
        if result:
            assert "2 suite(s) failed" in output


def test_manifest_pytest_process_isolation(
    repo_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import os

    runner = _load_runner(repo_root)
    child = tmp_path / "scripts/test/run_pytest.py"
    child.parent.mkdir(parents=True)
    child.write_text(
        "import os, sys\n"
        "from pathlib import Path\n"
        "assert os.getpid() != int(sys.argv[1])\n"
        "assert Path.cwd() == Path(sys.argv[2])\n"
        "assert sys.argv[3:] == ['target with spaces', '-q']\n"
        "assert 'deliver_closeout' not in sys.modules\n"
        "raise SystemExit(7)\n"
    )
    monkeypatch.setitem(sys.modules, "deliver_closeout", types.ModuleType("deliver_closeout"))
    monkeypatch.delenv("SW_COVERAGE", raising=False)
    args = [str(os.getpid()), str(tmp_path.resolve()), "target with spaces", "-q"]
    assert runner.run_suite_module(child, root=tmp_path, suite_args=args) == 7
