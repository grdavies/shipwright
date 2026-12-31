"""Setuptools build_py hook for the wheel's current runtime and integrations."""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from setuptools.command.build import build as _build
from setuptools.command.build_py import build_py as _build_py


def _sync_runtime_bundle(root: Path, stage: Path) -> None:
    path = root / "scripts" / "runtime_requirements.py"
    spec = importlib.util.spec_from_file_location("_sw_runtime_requirements", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load runtime_requirements from {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    # Reuse the ordinary bundle sync with the fresh distribution as its input.
    # Its output paths still point at the package being built.
    (stage / "scripts").symlink_to(root / "scripts", target_is_directory=True)
    (stage / "version.txt").symlink_to(root / "version.txt")
    (stage / "sw").symlink_to(root / "sw", target_is_directory=True)
    result = mod.sync_runtime_bundle(stage)
    if result.get("verdict") != "pass":
        raise RuntimeError(f"sync_runtime_bundle failed: {result!r}")


def _stage_distributions(root: Path, stage: Path) -> None:
    # The generator writes its reference index to core. Keep that write in the
    # wheel's scratch projection and use the real emitters with an empty dist.
    core = stage / "core"
    dist = stage / "dist"
    shutil.copytree(root / "core", core, symlinks=True)
    commands = (
        ["-m", "sw", "generate", "--all", "--core", core, "--dest", dist],
        [root / "scripts" / "docs_link_transform.py", "--root", stage],
        [root / "scripts" / "build_zipapp.py", "--root", root, "build", "--dest", dist],
    )
    for command in commands:
        subprocess.run([sys.executable, *command], cwd=root, check=True, stdout=subprocess.DEVNULL)


class build(_build):
    def finalize_options(self) -> None:
        if "bdist_wheel" in self.distribution.commands:
            # Keep setuptools' build and wheel-install staging fresh for the
            # whole backend invocation without modifying an existing build.
            self._wheel_staging = TemporaryDirectory(prefix="shipwright-wheel-build-")
            self.build_base = self._wheel_staging.name
            self.build_purelib = self.build_platlib = self.build_lib = None
            self.build_temp = self.build_scripts = None
        super().finalize_options()


class build_py(_build_py):
    def run(self) -> None:
        root = Path(__file__).resolve().parents[1]
        with TemporaryDirectory(prefix="shipwright-wheel-") as directory:
            stage = Path(directory)
            _stage_distributions(root, stage)
            _sync_runtime_bundle(root, stage)

        super().run()
