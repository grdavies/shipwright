"""Refresh the local scanner regression pin after release dist generation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import shutil
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_zipapp

PLATFORMS = ("claude-code", "codex", "cursor")
PIN_PATH = Path("scripts/unit_tests/test_zipapp_fresh_install.py")
PIN = re.compile(rb"(?m)^_SCANNER_LOCAL_REGRESSION_SHA256 = '([0-9a-f]{64})'$")


def verified_digest(root: Path) -> tuple[str, str]:
    version = build_zipapp.read_version(root)
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:[-+][A-Za-z0-9.+-]+)?", version):
        raise ValueError("invalid release version")
    release_versions = json.loads((root / ".release-please-manifest.json").read_bytes())
    if not isinstance(release_versions, dict) or release_versions.get(".") != version:
        raise ValueError("release manifest version differs from version.txt")

    with TemporaryDirectory(prefix="sw-regression-archive-") as scratch:
        reference = Path(scratch)
        result = build_zipapp.build_archive(root, reference)
        archive = Path(result["versionedPath"])
        manifest = Path(result["manifestPath"])
        stamp = Path(result["distributionStampPath"])
        with ZipFile(archive) as built:
            if sorted(built.namelist()) != sorted([*result["modules"], "__main__.py"]):
                raise ValueError("rebuilt archive members differ from the build manifest")

        for platform in PLATFORMS:
            dist = root / "dist" / platform
            for expected in (archive, manifest, stamp):
                path = dist / expected.name
                if path.is_symlink() or path.read_bytes() != expected.read_bytes():
                    raise ValueError(f"{path.relative_to(root)} differs from the source build")
            for name in ("shipwright.pyz", "shipwright.manifest.json"):
                path = dist / name
                if not path.is_symlink() or path.readlink() != (reference / name).readlink():
                    raise ValueError(f"{path.relative_to(root)} has the wrong release alias")

    return version, result["sha256"]


def refresh(root: Path) -> dict:
    version, digest = verified_digest(root)
    path = root / PIN_PATH
    if path.is_symlink():
        raise ValueError("local regression fixture must be a regular file")
    original = path.read_bytes()
    matches = list(PIN.finditer(original))
    if len(matches) != 1:
        raise ValueError("expected exactly one local regression pin")
    start, end = matches[0].span(1)
    replacement = original[:start] + digest.encode("ascii") + original[end:]
    if replacement != original:
        with TemporaryDirectory(prefix=".scanner-pin-", dir=path.parent) as scratch:
            updated = Path(scratch) / path.name
            updated.write_bytes(replacement)
            shutil.copymode(path, updated)
            updated.replace(path)
    return {"version": version, "sha256": digest, "updated": replacement != original}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    try:
        print(json.dumps(refresh(args.root.resolve())))
    except (OSError, ValueError, build_zipapp.ZipappCompletenessError) as exc:
        parser.exit(2, f"scanner regression pin: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
