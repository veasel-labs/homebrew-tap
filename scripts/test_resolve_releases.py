import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).with_name("resolve_releases.py")
SPEC = importlib.util.spec_from_file_location("resolve_releases", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def _sha(label: str) -> str:
    # Produce a deterministic valid 64-char lowercase hex digest.
    import hashlib

    return hashlib.sha256(label.encode()).hexdigest()


def _release(
    tag: str,
    *,
    draft: bool = False,
    immutable: bool = True,
    has_manifest: bool = True,
    has_cli: bool = False,
    has_desktop: bool = False,
    cli_sha: str | None = None,
    desktop_sha: str | None = None,
) -> dict[str, object]:
    version = tag.removeprefix("v")
    assets: list[dict[str, object]] = []
    if has_manifest:
        assets.append(
            {
                "name": "release.json",
                "digest": f"sha256:{_sha(f'{tag}:manifest')}",
                "browser_download_url": f"https://github.com/veasel-labs/veasel/releases/download/{tag}/release.json",
            }
        )
    if has_cli:
        assets.append(
            {
                "name": "veasel-macOS.tar.gz",
                "digest": f"sha256:{cli_sha or _sha(f'{tag}:cli')}",
            }
        )
    if has_desktop:
        dmg_name = f"veasel-desktop-{version}-mac-arm64.dmg"
        assets.append(
            {
                "name": dmg_name,
                "digest": f"sha256:{desktop_sha or _sha(f'{tag}:desktop')}",
            }
        )
    return {
        "tag_name": tag,
        "draft": draft,
        "immutable": immutable,
        "assets": assets,
    }


class ResolveReleasesTests(unittest.TestCase):
    def test_parse_version_orders_stable_above_prerelease(self):
        self.assertLess(
            MODULE.parse_version("v0.172.1-next.0"),
            MODULE.parse_version("v0.172.1-next.2"),
        )
        self.assertLess(
            MODULE.parse_version("v0.172.1-next.9"),
            MODULE.parse_version("v0.172.1"),
        )
        self.assertLess(
            MODULE.parse_version("0.172.1"),
            MODULE.parse_version("0.173.0-next.0"),
        )

    def test_latest_release_without_macos_assets_resolves_cli_and_desktop_independently(self):
        releases = [
            _release("v0.93.1-next.0", draft=True, has_cli=True, has_desktop=True),
            _release("screenshots-abc123def456", has_manifest=False),
            _release("v0.176.0-next.0"),
            _release("v0.175.0-next.0"),
            _release("v0.174.0-next.0", has_cli=True),
            _release("v0.173.0-next.0", has_cli=True),
            _release("v0.172.1-next.0", has_cli=True, has_desktop=True),
        ]
        result = MODULE.resolve_releases(
            releases,
            current_cli_version="0.172.0-next.0",
            current_cli_sha=_sha("v0.172.0-next.0:cli"),
            current_desktop_version="0.172.0-next.0",
            current_desktop_sha=_sha("v0.172.0-next.0:desktop"),
        )
        self.assertEqual(result["cli_tag"], "v0.174.0-next.0")
        self.assertTrue(result["cli_update"])
        self.assertEqual(result["desktop_tag"], "v0.172.1-next.0")
        self.assertTrue(result["desktop_update"])
        self.assertFalse(result["already_current"])
        self.assertEqual(
            result["pr_title"],
            "chore: update Veasel Code to v0.174.0-next.0 and Desktop to v0.172.1-next.0",
        )
        self.assertEqual(
            result["branch_prefix"],
            "automation/cask-update-v0.174.0-next.0-desktop-v0.172.1-next.0-",
        )

    def test_cli_only_newer_release_updates_cli_and_keeps_desktop(self):
        current_desktop_sha = _sha("v0.172.1-next.0:desktop")
        releases = [
            _release("v0.176.0-next.0"),
            _release("v0.174.0-next.0", has_cli=True),
            _release(
                "v0.172.1-next.0",
                has_cli=True,
                has_desktop=True,
                desktop_sha=current_desktop_sha,
            ),
        ]
        result = MODULE.resolve_releases(
            releases,
            current_cli_version="0.172.1-next.0",
            current_cli_sha=_sha("v0.172.1-next.0:cli"),
            current_desktop_version="0.172.1-next.0",
            current_desktop_sha=current_desktop_sha,
        )
        self.assertEqual(result["cli_tag"], "v0.174.0-next.0")
        self.assertTrue(result["cli_update"])
        self.assertEqual(result["desktop_tag"], "v0.172.1-next.0")
        self.assertFalse(result["desktop_update"])
        self.assertFalse(result["already_current"])
        self.assertEqual(result["pr_title"], "chore: update Veasel Code to v0.174.0-next.0")
        self.assertEqual(result["branch_prefix"], "automation/cask-update-v0.174.0-next.0-")

    def test_desktop_only_newer_release_updates_desktop_and_keeps_cli(self):
        current_cli_sha = _sha("v0.174.0-next.0:cli")
        releases = [
            _release("v0.175.0-next.0", has_desktop=True),
            _release("v0.174.0-next.0", has_cli=True, cli_sha=current_cli_sha),
        ]
        result = MODULE.resolve_releases(
            releases,
            current_cli_version="0.174.0-next.0",
            current_cli_sha=current_cli_sha,
            current_desktop_version="0.172.1-next.0",
            current_desktop_sha=_sha("v0.172.1-next.0:desktop"),
        )
        self.assertEqual(result["cli_tag"], "v0.174.0-next.0")
        self.assertFalse(result["cli_update"])
        self.assertEqual(result["desktop_tag"], "v0.175.0-next.0")
        self.assertTrue(result["desktop_update"])
        self.assertFalse(result["already_current"])
        self.assertEqual(result["pr_title"], "chore: update Veasel Desktop to v0.175.0-next.0")
        self.assertEqual(
            result["branch_prefix"], "automation/cask-update-desktop-v0.175.0-next.0-"
        )

    def test_no_downgrade_protection_when_only_older_releases_have_assets(self):
        releases = [
            _release("v0.176.0-next.0"),
            _release("v0.174.0-next.0", has_cli=True, has_desktop=True),
        ]
        result = MODULE.resolve_releases(
            releases,
            current_cli_version="0.175.0-next.0",
            current_cli_sha=_sha("v0.175.0-next.0:cli"),
            current_desktop_version="0.175.0-next.0",
            current_desktop_sha=_sha("v0.175.0-next.0:desktop"),
        )
        self.assertEqual(result["cli_tag"], "")
        self.assertFalse(result["cli_update"])
        self.assertEqual(result["desktop_tag"], "")
        self.assertFalse(result["desktop_update"])
        self.assertTrue(result["already_current"])

    def test_both_already_current_returns_already_current_true(self):
        cli_sha = _sha("v0.174.0-next.0:cli")
        desktop_sha = _sha("v0.172.1-next.0:desktop")
        releases = [
            _release("v0.176.0-next.0"),
            _release("v0.174.0-next.0", has_cli=True, cli_sha=cli_sha),
            _release(
                "v0.172.1-next.0",
                has_cli=True,
                has_desktop=True,
                desktop_sha=desktop_sha,
            ),
        ]
        result = MODULE.resolve_releases(
            releases,
            current_cli_version="0.174.0-next.0",
            current_cli_sha=cli_sha,
            current_desktop_version="0.172.1-next.0",
            current_desktop_sha=desktop_sha,
        )
        self.assertFalse(result["cli_update"])
        self.assertFalse(result["desktop_update"])
        self.assertTrue(result["already_current"])
        self.assertEqual(result["pr_title"], "")

    def test_skips_non_immutable_and_manifest_invalid_releases(self):
        releases = [
            _release("v0.176.0-next.0", immutable=False, has_cli=True, has_desktop=True),
            _release("v0.175.0-next.0", has_cli=True, has_desktop=True),
            _release("v0.174.0-next.0", has_cli=True),
            _release("v0.172.1-next.0", has_cli=True, has_desktop=True),
        ]
        result = MODULE.resolve_releases(
            releases,
            current_cli_version="0.172.0-next.0",
            current_cli_sha=_sha("v0.172.0-next.0:cli"),
            current_desktop_version="0.172.0-next.0",
            current_desktop_sha=_sha("v0.172.0-next.0:desktop"),
            validate_cli_manifest=lambda _rel, tag: tag != "v0.175.0-next.0",
            validate_desktop_manifest=lambda _rel, tag: tag != "v0.175.0-next.0",
        )
        self.assertEqual(result["cli_tag"], "v0.174.0-next.0")
        self.assertEqual(result["desktop_tag"], "v0.172.1-next.0")

    def test_explicit_input_tag_allows_partial_cli_only_release(self):
        releases = [_release("v0.174.0-next.0", has_cli=True)]
        result = MODULE.resolve_releases(
            releases,
            current_cli_version="0.172.1-next.0",
            current_cli_sha=_sha("v0.172.1-next.0:cli"),
            current_desktop_version="0.172.1-next.0",
            current_desktop_sha=_sha("v0.172.1-next.0:desktop"),
            input_tag="v0.174.0-next.0",
        )
        self.assertEqual(result["cli_tag"], "v0.174.0-next.0")
        self.assertTrue(result["cli_update"])
        self.assertEqual(result["desktop_tag"], "")
        self.assertFalse(result["desktop_update"])
        self.assertFalse(result["already_current"])

    def test_explicit_input_tag_fails_when_neither_asset_exists(self):
        releases = [_release("v0.176.0-next.0")]
        with self.assertRaisesRegex(ValueError, "no verified macOS CLI or Desktop assets"):
            MODULE.resolve_releases(
                releases,
                current_cli_version="0.172.1-next.0",
                current_cli_sha=_sha("v0.172.1-next.0:cli"),
                current_desktop_version="0.172.1-next.0",
                current_desktop_sha=_sha("v0.172.1-next.0:desktop"),
                input_tag="v0.176.0-next.0",
            )

    def test_explicit_input_tag_refuses_downgrade(self):
        releases = [_release("v0.172.0-next.0", has_cli=True)]
        with self.assertRaisesRegex(ValueError, "Refusing to downgrade veasel-code"):
            MODULE.resolve_releases(
                releases,
                current_cli_version="0.172.1-next.0",
                current_cli_sha=_sha("v0.172.1-next.0:cli"),
                current_desktop_version="0.172.1-next.0",
                current_desktop_sha=_sha("v0.172.1-next.0:desktop"),
                input_tag="v0.172.0-next.0",
            )

    def test_explicit_input_tag_rejects_non_immutable_release(self):
        releases = [_release("v0.174.0-next.0", immutable=False, has_cli=True)]
        with self.assertRaisesRegex(ValueError, "not an immutable published release"):
            MODULE.resolve_releases(
                releases,
                current_cli_version="0.172.1-next.0",
                current_cli_sha=_sha("v0.172.1-next.0:cli"),
                current_desktop_version="0.172.1-next.0",
                current_desktop_sha=_sha("v0.172.1-next.0:desktop"),
                input_tag="v0.174.0-next.0",
            )

    def test_live_manifest_validator_verifies_and_skips_bad_release(self):
        tag = "v0.174.0-next.0"
        commit = "a" * 40
        cli_bytes = b"cli-archive"
        cli_digest = MODULE.verify_release.sha256(cli_bytes)
        manifest = {
            "tag": tag,
            "version": "0.174.0-next.0",
            "source_commit": commit,
            "platforms": {
                "macos": {"status": "published", "ci_result": "success", "arch": "arm64"}
            },
            "assets": [
                {
                    "name": "veasel-macOS.tar.gz",
                    "platform": "macos",
                    "arch": "arm64",
                    "kind": "cli-archive",
                    "sha256": cli_digest,
                }
            ],
        }
        manifest_bytes = json.dumps(manifest).encode()
        manifest_url = f"https://github.com/veasel-labs/veasel/releases/download/{tag}/release.json"
        release = {
            "tag_name": tag,
            "draft": False,
            "immutable": True,
            "assets": [
                {
                    "name": "release.json",
                    "digest": f"sha256:{MODULE.verify_release.sha256(manifest_bytes)}",
                    "browser_download_url": manifest_url,
                },
                {
                    "name": "veasel-macOS.tar.gz",
                    "digest": f"sha256:{cli_digest}",
                },
            ],
        }
        with patch.object(MODULE.verify_release, "request", return_value=manifest_bytes), patch.object(
            MODULE.verify_release, "resolve_tag_commit", return_value=commit
        ):
            self.assertTrue(MODULE.validate_cli_manifest_live(release, tag))

        manifest["platforms"]["macos"]["status"] = "unavailable"
        bad_manifest_bytes = json.dumps(manifest).encode()
        release["assets"][0]["digest"] = f"sha256:{MODULE.verify_release.sha256(bad_manifest_bytes)}"
        with patch.object(MODULE.verify_release, "request", return_value=bad_manifest_bytes), patch.object(
            MODULE.verify_release, "resolve_tag_commit", return_value=commit
        ):
            self.assertFalse(MODULE.validate_cli_manifest_live(release, tag))

    def test_write_github_output_and_read_cask_metadata(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            cask = root / "veasel-code.rb"
            cask.write_text(
                'cask "veasel-code" do\n'
                '  version "0.172.1-next.0"\n'
                f'  sha256 "{_sha("abc")}"\n'
                'end\n'
            )
            self.assertEqual(MODULE.read_cask_metadata(cask), ("0.172.1-next.0", _sha("abc")))
            output = root / "github_output"
            MODULE.write_github_output(
                output,
                {"cli_update": True, "already_current": False, "cli_tag": "v0.174.0-next.0"},
            )
            self.assertEqual(
                output.read_text(),
                "cli_update=true\nalready_current=false\ncli_tag=v0.174.0-next.0\n",
            )


if __name__ == "__main__":
    unittest.main()
