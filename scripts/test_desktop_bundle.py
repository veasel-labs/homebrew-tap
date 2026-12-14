import importlib.util
import plistlib
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("desktop_bundle.py")
SPEC = importlib.util.spec_from_file_location("desktop_bundle", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def _create_app_bundle(root: Path, app_name: str, executable_name: str, *, mode: int = 0o755) -> Path:
    app_dir = root / app_name
    macos_dir = app_dir / "Contents" / "MacOS"
    macos_dir.mkdir(parents=True)
    plist_path = app_dir / "Contents" / "Info.plist"
    with plist_path.open("wb") as handle:
        plistlib.dump(
            {
                "CFBundleName": app_name.removesuffix(".app"),
                "CFBundleExecutable": executable_name,
                "CFBundleIdentifier": "com.veasel.desktop",
            },
            handle,
        )
    executable_path = macos_dir / executable_name
    executable_path.write_bytes(b"#!/bin/sh\nexit 0\n")
    executable_path.chmod(mode)
    return app_dir


class DesktopBundleTests(unittest.TestCase):
    def test_detect_vulpi_and_legacy_app_bundles(self):
        for app_name, executable in (("Veasel-desktop.app", "veasel-desktop"), ("Veasel.app", "Veasel")):
            with tempfile.TemporaryDirectory() as temporary:
                mount_dir = Path(temporary)
                _create_app_bundle(mount_dir, app_name, executable)
                self.assertEqual(MODULE.detect_app_bundle(mount_dir), (app_name, executable))

    def test_detect_rejects_unknown_or_multiple_app_bundles(self):
        with tempfile.TemporaryDirectory() as temporary:
            mount_dir = Path(temporary)
            _create_app_bundle(mount_dir, "Other.app", "other")
            with self.assertRaisesRegex(ValueError, "Unexpected .app bundle"):
                MODULE.detect_app_bundle(mount_dir)

        with tempfile.TemporaryDirectory() as temporary:
            mount_dir = Path(temporary)
            _create_app_bundle(mount_dir, "Veasel.app", "Veasel")
            _create_app_bundle(mount_dir, "Veasel-desktop.app", "veasel-desktop")
            with self.assertRaisesRegex(ValueError, "Expected exactly one .app bundle"):
                MODULE.detect_app_bundle(mount_dir)

    def test_verify_installed_app_reads_cask_and_checks_executable(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            cask = root / "veasel-desktop.rb"
            cask.write_text('cask "veasel-desktop" do\n  app "Veasel-desktop.app"\nend\n')
            apps_dir = root / "Applications"
            apps_dir.mkdir()
            _create_app_bundle(apps_dir, "Veasel-desktop.app", "veasel-desktop")
            executable = MODULE.verify_installed_app(cask, apps_dir)
            self.assertEqual(executable, apps_dir / "Veasel-desktop.app/Contents/MacOS/veasel-desktop")

    def test_verify_installed_app_rejects_non_executable_binary(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            cask = root / "veasel-desktop.rb"
            cask.write_text('cask "veasel-desktop" do\n  app "Veasel-desktop.app"\nend\n')
            apps_dir = root / "Applications"
            apps_dir.mkdir()
            _create_app_bundle(apps_dir, "Veasel-desktop.app", "veasel-desktop", mode=0o644)
            with self.assertRaisesRegex(ValueError, "not executable"):
                MODULE.verify_installed_app(cask, apps_dir)


if __name__ == "__main__":
    unittest.main()
