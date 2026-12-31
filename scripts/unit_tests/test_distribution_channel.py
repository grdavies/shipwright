"""PRD 345 R1–R3 — distribution channel packaging and namespace."""

from __future__ import annotations

import importlib.util
import json
import re
import os
import subprocess
import sys
import zipfile
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import pytest

from unit_tests._harness_runtime import isolated_source_fixture, isolated_git_environment


@pytest.fixture(autouse=True)
def _isolate_git_environment(monkeypatch):
    # Imported helpers also spawn Git, so isolate the whole test process.
    for key in list(os.environ):
        if key.startswith("GIT_"):
            monkeypatch.delenv(key)
    for key, value in isolated_git_environment({}).items():
        monkeypatch.setenv(key, value)


@pytest.fixture(scope="session")
def repo_root():
    """Own all source, generation, and index mutations used by distribution tests."""
    source = Path(__file__).resolve().parents[2]
    with isolated_source_fixture(source, extra_inputs=("sw", "platforms", "dist")) as root:
        yield root

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_dist import build_wheel  # noqa: E402
from runtime_requirements import HANDOFF_RUNTIME_MODULES, bundle_targets, sync_runtime_bundle  # noqa: E402


def _pyproject_text() -> str:
    return (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")


def test_pyproject_uses_non_colliding_package_name() -> None:
    """The release contract reverted the distribution name to shipwright (#1144)."""
    text = _pyproject_text()
    match = re.search(r'^name\s*=\s*"([^"]+)"', text, flags=re.MULTILINE)
    assert match is not None
    assert match.group(1) == "shipwright"


def test_console_entry_keeps_shipwright_command() -> None:
    """R1 — console script name stays ``shipwright`` after package rename."""
    assert 'shipwright = "sw.console:main"' in _pyproject_text()


def test_sync_runtime_bundle_mirrors_scripts_and_dist(tmp_path: Path) -> None:
    """R2 — runtime bundle lands under sw/ for wheel installs."""
    root = tmp_path / "repo"
    (root / "scripts").mkdir(parents=True)
    (root / "scripts" / "version.py").write_text('__version__ = "9.9.9"\n', encoding="utf-8")
    (root / "scripts" / "install.py").write_text("# stub\n", encoding="utf-8")
    (root / "scripts" / "unit_tests").mkdir()
    (root / "scripts" / "unit_tests" / "skip.py").write_text("# skip\n", encoding="utf-8")
    (root / "dist" / "cursor").mkdir(parents=True)
    (root / "dist" / "cursor" / "version.txt").write_text("9.9.9\n", encoding="utf-8")
    (root / "version.txt").write_text("9.9.9\n", encoding="utf-8")

    for rel in HANDOFF_RUNTIME_MODULES:
        dependency = root / rel
        dependency.parent.mkdir(parents=True, exist_ok=True)
        dependency.write_text(f"# synthetic runtime dependency: {rel}\\n", encoding="utf-8")

    result = sync_runtime_bundle(root)
    assert result["verdict"] == "pass", result
    assert result["handoff"]["verdict"] == "pass"
    for rel in HANDOFF_RUNTIME_MODULES:
        assert (root / "sw" / rel).read_bytes() == (root / rel).read_bytes()
    targets = bundle_targets(root)
    assert (targets["scripts"] / "version.py").is_file()
    assert (targets["scripts"] / "install.py").is_file()
    assert not (targets["scripts"] / "unit_tests" / "skip.py").exists()
    assert (targets["dist"] / "cursor" / "version.txt").is_file()
    assert (targets["version.txt"]).read_text(encoding="utf-8").strip() == "9.9.9"


def _built_wheels(wheel_dir: Path) -> list[Path]:
    return sorted(wheel_dir.glob("shipwright*.whl"))


def test_wheel_is_self_contained(repo_root: Path, tmp_path: Path) -> None:
    """R2/R3 — wheel built after bundle sync includes scripts + dist payloads."""
    missing = []
    for rel in ("scripts/version.py", "dist/cursor/version.txt", "version.txt"):
        if not (repo_root / rel).is_file() and not (repo_root / rel).parent.is_dir():
            missing.append(rel)
    if missing:
        pytest.skip(f"runtime sources not present in checkout: {missing}")

    sync_runtime_bundle(repo_root)
    wheel_dir = tmp_path / "wheels"
    wheel_dir.mkdir()
    for stale in ("shipwright_workflow-9.9.9-py3-none-any.whl", "shipwright-99.0.0-py3-none-any.whl"):
        (wheel_dir / stale).write_bytes(b"stale")
    wheel = Path(build_wheel(repo_root, out_dir=wheel_dir)["wheel"])
    assert wheel.parent == wheel_dir
    assert wheel.name.startswith("shipwright-" + (repo_root / "version.txt").read_text().strip() + "-")
    with zipfile.ZipFile(wheel) as archive:
        names = set(archive.namelist())
    assert any(name.startswith("sw/scripts/version.py") for name in names)
    assert any(name.startswith("sw/dist/") for name in names)


def test_wheel_bundles_version_without_manual_presync(repo_root: Path, tmp_path: Path) -> None:
    """R2 — a plain PEP 517 build packs the current default runtime and stamp."""
    if not (repo_root / "scripts" / "version.py").is_file():
        pytest.skip("scripts/version.py missing")
    if not (repo_root / "version.txt").is_file():
        pytest.skip("version.txt missing")

    # Simulate a clean git checkout where sw/scripts has not been synced yet.
    mirrored = repo_root / "sw" / "scripts"
    if mirrored.exists():
        import shutil

        shutil.rmtree(mirrored)

    wheel_dir = tmp_path / "wheels-no-presync"
    wheel_dir.mkdir()
    proc = subprocess.run(
        [sys.executable, "-m", "pip", "wheel", ".", "--no-deps", "-w", str(wheel_dir)],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr or proc.stdout
    wheels = _built_wheels(wheel_dir)
    assert wheels, "expected shipwright*.whl from plain PEP 517 build"
    expected_version = (repo_root / "version.txt").read_text(encoding="utf-8").strip()
    stamp_name = "shipwright-distribution-stamp.json"
    with zipfile.ZipFile(wheels[0]) as archive:
        assert "sw/scripts/version.py" in archive.namelist()
        assert archive.read("sw/version.txt").decode("utf-8").strip() == expected_version
        payload = archive.read("sw/dist/shipwright.pyz")
        assert payload == archive.read(f"sw/dist/shipwright-{expected_version}.pyz")
        stamp = json.loads(archive.read(f"sw/dist/{stamp_name}"))
        manifest = json.loads(archive.read(f"sw/dist/shipwright-{expected_version}.manifest.json"))
    assert stamp["releaseVersion"] == expected_version
    assert stamp["integrity"]["sha256"] == sha256(payload).hexdigest()
    with zipfile.ZipFile(BytesIO(payload)) as runtime:
        embedded = json.loads(runtime.read(stamp_name))
        assert embedded["releaseVersion"] == expected_version
        assert embedded["distributionOrigin"] == stamp["distributionOrigin"]
        assert sorted(runtime.namelist()) == sorted([*manifest["modules"], "__main__.py"])


def test_getting_started_documents_shipwright_workflow_package() -> None:
    """Adopter docs use the current isolated release installation commands."""
    docs = (REPO_ROOT / "core/documentation/getting-started.md").read_text(encoding="utf-8")
    assert "uv tool install shipwright --from git+https://github.com/grdavies/shipwright.git@vX.Y.Z" in docs
    assert "pipx install git+https://github.com/grdavies/shipwright.git@vX.Y.Z" in docs


def test_release_workflow_has_clean_wheel_install(repo_root: Path) -> None:
    """R3 — release workflow validates wheel install in a clean environment."""
    workflow = (repo_root / ".github/workflows/release.yml").read_text(encoding="utf-8")
    assert "wheel-clean-install" in workflow or "wheel clean" in workflow.lower()
    assert "build_dist.py" in workflow
    assert 'json.load(sys.stdin)["wheel"]["wheel"]' in workflow
    assert "shipwright_workflow-" not in workflow
    assert "python -I -" in workflow


@pytest.mark.parametrize("outputs", [[], ["shipwright_workflow-1.whl"], ["shipwright-1.whl", "shipwright-2.whl"]])
def test_wheel_selection_fails_closed(tmp_path, monkeypatch, outputs):
    def emit(argv, **kwargs):
        staging = Path(argv[argv.index("-w") + 1])
        for name in outputs:
            (staging / name).touch()
        return subprocess.CompletedProcess(argv, 0)

    monkeypatch.setattr(subprocess, "run", emit)
    with pytest.raises(RuntimeError, match="exactly one shipwright wheel"):
        build_wheel(tmp_path, out_dir=tmp_path)
    assert not list(tmp_path.iterdir())


def test_wheel_uses_fresh_distributions_on_each_build(repo_root: Path, tmp_path: Path) -> None:
    source_extra = repo_root / "dist/cursor/fixture-old.pyz"
    cached = ("sw/dist/cursor/fixture-cached.pyz", "sw/scripts/fixture-cached.py",
              "sw/core/fixture-cached.json", "fixture-unrelated.txt")
    old_build = repo_root / "build/lib"
    data = b"synthetic extra artifact\n"
    for path in (source_extra, *(old_build / name for name in cached)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    version_file = repo_root / "version.txt"
    original = version_file.read_bytes()
    versions = (original.decode().strip(), "0.0.427")
    integrations = ("cursor", "claude-code", "codex", "opencode")

    try:
        for i, value in enumerate(versions):
            version_file.write_text(value + "\n", encoding="utf-8")
            wheel = Path(build_wheel(repo_root, out_dir=tmp_path / f"build-{i}")["wheel"])
            with zipfile.ZipFile(wheel) as payload:
                names = set(payload.namelist())
                assert "sw/dist/cursor/fixture-old.pyz" not in names
                assert names.isdisjoint(cached)
                for integration in integrations:
                    prefix = f"sw/dist/{integration}/"
                    assert any(name.startswith(prefix) for name in names), integration
                archive = payload.read("sw/dist/shipwright.pyz")
                assert archive == payload.read(f"sw/dist/shipwright-{value}.pyz")
                stamp = json.loads(payload.read("sw/dist/shipwright-distribution-stamp.json"))
                assert stamp["releaseVersion"] == value
                assert stamp["integrity"]["sha256"] == sha256(archive).hexdigest()
                if i:
                    previous = versions[0]
                    assert f"sw/dist/shipwright-{previous}.pyz" not in names
                    assert f"sw/dist/shipwright-{previous}.manifest.json" not in names
                    assert all(f"sw/dist/{platform}/shipwright-{previous}.pyz" not in names
                               for platform in integrations)
            assert source_extra.read_bytes() == data
            assert all((old_build / name).read_bytes() == data for name in cached)
    finally:
        version_file.write_bytes(original)
        source_extra.unlink()
