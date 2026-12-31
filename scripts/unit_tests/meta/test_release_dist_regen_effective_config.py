"""Release-dist-regen workflow guards effective_config_gen + projection staging (PRD 329 R7)."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

WORKFLOW_REL = Path(".github/workflows/release-dist-regen.yml")
EFFECTIVE_CONFIG_CMD = "python3 scripts/effective_config_gen.py all --write"
STAGED_PATHS = (
    "core/documentation/configuration.md",
    "core/sw-reference/generated/effective-config.json",
    "core/sw-reference/generated/upgrade-manifest-*.json",
)


def _workflow_text(repo_root: Path) -> str:
    path = repo_root / WORKFLOW_REL
    assert path.is_file(), f"missing workflow {WORKFLOW_REL}"
    return path.read_text(encoding="utf-8")


def test_release_dist_regen_runs_effective_config_gen(repo_root: Path) -> None:
    """R7 — workflow must invoke effective_config_gen all --write on release-please heads."""
    body = _workflow_text(repo_root)
    assert EFFECTIVE_CONFIG_CMD in body, (
        f"{WORKFLOW_REL} must run `{EFFECTIVE_CONFIG_CMD}` "
        "(regression guard for release-please effective-config auto-regen)"
    )


@pytest.mark.parametrize("staged_path", STAGED_PATHS)
def test_release_dist_regen_stages_projection_paths(repo_root: Path, staged_path: str) -> None:
    """R7 — preflight must stage effective-config projection outputs."""
    body = _workflow_text(repo_root)
    assert f"git add {staged_path}" in body, (
        f"{WORKFLOW_REL} must stage `{staged_path}` when projections change"
    )


def test_release_dist_regen_guards_release_please_head(repo_root: Path) -> None:
    """R6/R7 — fork guard and release-please head ref remain wired."""
    body = _workflow_text(repo_root)
    assert "github.event.pull_request.head.repo.full_name == github.repository" in body
    assert "release-please--branches--main" in body



PIN_FILE = Path("scripts/unit_tests/test_zipapp_fresh_install.py")
REFRESH_CMD = "python3 scripts/test/refresh_scanner_regression_pin.py"


def test_release_dist_regen_refreshes_and_stages_local_scanner_pin(repo_root: Path) -> None:
    body = _workflow_text(repo_root)
    assert body.index("python3 -m sw generate --all") < body.index(REFRESH_CMD)
    assert body.index(REFRESH_CMD) < body.index(f"git add {PIN_FILE}")


@pytest.fixture
def release_candidate(repo_root: Path, tmp_path: Path):
    fixture = tmp_path / "source"
    (fixture / "scripts/unit_tests").mkdir(parents=True)
    for subtree in ("handoff", "schemas", "mcp", "tests/fixtures/bundle_self_test",
                    "sw-reference/provider-conformance", "sw-reference/linear-promotion"):
        (fixture / "core" / subtree).mkdir(parents=True)
    (fixture / "scripts/example.py").write_text("VALUE = 1\n")
    (fixture / "version.txt").write_text("9.8.7\n")
    (fixture / ".release-please-manifest.json").write_text('{".": "9.8.7"}')
    reference = tmp_path / "reference"
    build = subprocess.run(
        [sys.executable, str(repo_root / "scripts/build_zipapp.py"), "--root", str(fixture),
         "build", "--dest", str(reference)],
        capture_output=True, text=True,
    )
    assert build.returncode == 0, build.stderr
    for platform in ("claude-code", "codex", "cursor"):
        shutil.copytree(reference, fixture / "dist" / platform, symlinks=True)
    pin = fixture / PIN_FILE
    original = (
        f"_SCANNER_LOCAL_REGRESSION_SHA256 = '{'a' * 64}'\n"
        f"_SCANNER_CURRENT_ARCHIVE_SHA256 = '{'b' * 64}'\n"
        f"_SCANNER_CURRENT_CATALOG_SHA256 = '{'c' * 64}'\n"
    ).encode("ascii")
    pin.write_bytes(original)

    def refresh():
        return subprocess.run(
            [sys.executable, str(repo_root / "scripts/test/refresh_scanner_regression_pin.py"),
             "--root", str(fixture)],
            capture_output=True, text=True,
        )

    return fixture, pin, original, json.loads(build.stdout)["sha256"], refresh


def test_release_pin_refresh_changes_only_local_digest(release_candidate) -> None:
    _, pin, original, expected, refresh = release_candidate
    result = refresh()
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == {"version": "9.8.7", "sha256": expected, "updated": True}
    assert pin.read_bytes() == original.replace(b"a" * 64, expected.encode("ascii"), 1)
    assert json.loads(refresh().stdout)["updated"] is False


@pytest.mark.parametrize(("relative", "message"), [
    ("scripts/example.py", "differs from the source build"),
    ("dist/codex/shipwright-9.8.7.pyz", "differs from the source build"),
    ("dist/cursor/shipwright-9.8.7.manifest.json", "differs from the source build"),
    ("dist/claude-code/shipwright-distribution-stamp.json", "differs from the source build"),
    ("dist/cursor/shipwright.pyz", "has the wrong release alias"),
    (".release-please-manifest.json", "differs from version.txt"),
])
def test_release_pin_refresh_rejects_drift(release_candidate, relative, message) -> None:
    fixture, pin, original, _, refresh = release_candidate
    changed = fixture / relative
    if changed.is_symlink():
        changed.unlink()
        changed.symlink_to("wrong-release.pyz")
    else:
        changed.write_bytes(b"{}")
    result = refresh()
    assert result.returncode == 2
    assert message in result.stderr
    assert pin.read_bytes() == original


def test_release_pin_refresh_refuses_duplicate_pin(release_candidate) -> None:
    _, pin, original, _, refresh = release_candidate
    duplicate = original + original.splitlines(keepends=True)[0]
    pin.write_bytes(duplicate)
    result = refresh()
    assert result.returncode == 2
    assert "expected exactly one local regression pin" in result.stderr
    assert pin.read_bytes() == duplicate



def test_release_regen_writes_projections_before_emit_then_verifies(repo_root: Path) -> None:
    body = _workflow_text(repo_root)
    commands = (
        "run: python3 scripts/effective_config_gen.py all --write",
        "run: python3 -m sw generate --all",
        "run: python3 scripts/effective_config_gen.py check",
        "run: python3 scripts/test/refresh_scanner_regression_pin.py",
    )
    offsets = [body.index(command) for command in commands]
    assert offsets == sorted(offsets)


def test_release_dist_regen_has_no_automatic_writer(repo_root: Path) -> None:
    body = _workflow_text(repo_root)
    assert "contents: write" not in body
    assert "persist-credentials: false" in body
    assert "github.event.pull_request.head.sha" in body
    assert "secrets.RELEASE_PLEASE_TOKEN" not in body
    assert "git commit" not in body and "git push" not in body
    assert "actions/upload-artifact" not in body
    assert "git diff --cached --quiet" in body and "exit 1" in body
