#!/usr/bin/env python3
"""Inspect and validate Veasel Desktop macOS .app bundles inside DMGs and casks."""

from __future__ import annotations

import os
import plistlib
import re
import sys
from pathlib import Path

ALLOWED_APP_BUNDLES = ("Veasel-desktop.app", "Veasel.app")
APP_STANZA_PATTERN = re.compile(r'(?m)^  app "(?P<app>[^"]+)"$')


def read_cask_app_name(cask_path: Path) -> str:
    content = cask_path.read_text()
    matches = APP_STANZA_PATTERN.findall(content)
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one app stanza in {cask_path}")
    app_name = matches[0]
    if app_name not in ALLOWED_APP_BUNDLES:
        raise ValueError(f"Unsupported Desktop app bundle in cask: {app_name}")
    return app_name


def _read_bundle_executable(app_path: Path) -> str:
    plist_path = app_path / "Contents" / "Info.plist"
    if not plist_path.is_file():
        raise ValueError(f"Missing Info.plist in {app_path}")
    with plist_path.open("rb") as handle:
        info = plistlib.load(handle)
    executable = info.get("CFBundleExecutable")
    if not isinstance(executable, str) or not executable or "/" in executable or "\\" in executable:
        raise ValueError(f"Invalid CFBundleExecutable in {plist_path}")
    return executable


def detect_app_bundle(mount_dir: Path) -> tuple[str, str]:
    """Detect the single allowed .app bundle in a mounted DMG directory."""
    if not mount_dir.is_dir():
        raise ValueError(f"Mounted DMG directory does not exist: {mount_dir}")
    bundles = sorted(
        entry for entry in mount_dir.iterdir() if entry.is_dir() and entry.name.endswith(".app")
    )
    if len(bundles) != 1:
        names = [bundle.name for bundle in bundles]
        raise ValueError(f"Expected exactly one .app bundle in DMG, found: {names}")
    app_path = bundles[0]
    if app_path.name not in ALLOWED_APP_BUNDLES:
        raise ValueError(f"Unexpected .app bundle in DMG: {app_path.name}")
    executable = _read_bundle_executable(app_path)
    executable_path = app_path / "Contents" / "MacOS" / executable
    if not executable_path.is_file():
        raise ValueError(f"Bundle executable is missing: {executable_path}")
    return app_path.name, executable


def verify_installed_app(cask_path: Path, applications_dir: Path = Path("/Applications")) -> Path:
    """Verify the cask's installed .app bundle and executable exist in Applications."""
    app_name = read_cask_app_name(cask_path)
    app_path = applications_dir / app_name
    if not app_path.is_dir():
        raise ValueError(f"Installed Desktop app bundle is missing: {app_path}")
    executable = _read_bundle_executable(app_path)
    executable_path = app_path / "Contents" / "MacOS" / executable
    if not executable_path.is_file() or not os.access(executable_path, os.X_OK):
        raise ValueError(f"Installed Desktop app executable is not executable: {executable_path}")
    return executable_path


def main() -> None:
    if len(sys.argv) == 3 and sys.argv[1] == "detect":
        app_name, _ = detect_app_bundle(Path(sys.argv[2]))
        print(app_name)
    elif len(sys.argv) == 3 and sys.argv[1] == "app-name":
        print(read_cask_app_name(Path(sys.argv[2])))
    elif len(sys.argv) in (3, 4) and sys.argv[1] == "verify-installed":
        applications_dir = Path(sys.argv[3]) if len(sys.argv) == 4 else Path("/Applications")
        print(verify_installed_app(Path(sys.argv[2]), applications_dir))
    else:
        raise SystemExit(
            "usage: desktop_bundle.py <detect <mount-dir> | app-name <cask> | verify-installed <cask> [applications-dir]>"
        )


if __name__ == "__main__":
    main()
