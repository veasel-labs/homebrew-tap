#!/usr/bin/env python3
"""Independently resolve the newest verified immutable Veasel macOS releases."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Callable
from urllib.parse import quote

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import verify_release  # noqa: E402

CLI_ASSET_NAME = "veasel-macOS.tar.gz"
MANIFEST_ASSET_NAME = "release.json"
DEFAULT_PER_PAGE = 30

VERSION_PATTERN = re.compile(
    r"^v?(?P<major>\d+)\.(?P<minor>\d+)\.(?P<patch>\d+)(?:-next\.(?P<next>\d+))?$"
)
CASK_VERSION_PATTERN = re.compile(r'(?m)^  version "([^"]+)"$')
CASK_SHA256_PATTERN = re.compile(r'(?m)^  sha256 "([^"]+)"$')

ManifestValidator = Callable[[dict[str, object], str], bool]


def parse_version(value: str) -> tuple[int, int, int, int, int]:
    """Parse a Veasel version or tag into a SemVer-ordered tuple."""
    match = VERSION_PATTERN.fullmatch(value.strip())
    if match is None:
        raise ValueError(f"Unsupported Veasel version or tag: {value}")
    major = int(match.group("major"))
    minor = int(match.group("minor"))
    patch = int(match.group("patch"))
    prerelease = match.group("next")
    if prerelease is None:
        return (major, minor, patch, 1, 0)
    return (major, minor, patch, 0, int(prerelease))


def desktop_asset_name(version: str) -> str:
    return f"veasel-desktop-{version}-mac-arm64.dmg"


def read_cask_metadata(cask_path: Path) -> tuple[str, str]:
    """Read (version, sha256) from a Homebrew cask file."""
    contents = cask_path.read_text()
    version_match = CASK_VERSION_PATTERN.search(contents)
    sha_match = CASK_SHA256_PATTERN.search(contents)
    if version_match is None:
        raise ValueError(f"Could not read cask version from {cask_path}")
    if sha_match is None:
        raise ValueError(f"Could not read cask sha256 from {cask_path}")
    return version_match.group(1), sha_match.group(1)


def find_asset(release: dict[str, object], name: str) -> dict[str, object] | None:
    """Return the unique release asset matching name if present."""
    assets = release.get("assets")
    if not isinstance(assets, list):
        return None
    matches = [item for item in assets if isinstance(item, dict) and item.get("name") == name]
    if len(matches) != 1:
        return None
    return matches[0]


def asset_sha256(release: dict[str, object], name: str) -> str | None:
    """Return the verified sha256 hex digest from GitHub release metadata, or None."""
    asset = find_asset(release, name)
    if asset is None:
        return None
    digest = asset.get("digest")
    if not isinstance(digest, str) or not digest.startswith("sha256:"):
        return None
    hex_digest = digest.removeprefix("sha256:")
    if not verify_release.SHA256_PATTERN.fullmatch(hex_digest):
        return None
    return hex_digest


def is_immutable_published_release(release: dict[str, object]) -> bool:
    """Return True if release is a published, immutable release with a valid tag."""
    tag = release.get("tag_name")
    if not isinstance(tag, str) or verify_release.TAG_PATTERN.fullmatch(tag) is None:
        return False
    if release.get("draft") is not False:
        return False
    if release.get("immutable") is not True:
        return False
    if not isinstance(release.get("assets"), list):
        return False
    return True


def _download_and_validate_manifest(
    release: dict[str, object],
    tag: str,
    kind: str,
    expected_asset_sha: str,
) -> bool:
    """Fetch release.json for tag and validate CLI or Desktop manifest metadata."""
    manifest_asset = find_asset(release, MANIFEST_ASSET_NAME)
    if manifest_asset is None:
        return False
    download_url = manifest_asset.get("browser_download_url")
    if not isinstance(download_url, str) or not download_url.startswith("https://"):
        raise ValueError(f"Release {tag} has no valid download URL for {MANIFEST_ASSET_NAME}")
    manifest_bytes = verify_release.request(download_url)
    verify_release.verify_github_asset_digest(release, MANIFEST_ASSET_NAME, manifest_bytes)
    source_commit = verify_release.resolve_tag_commit(tag)
    try:
        manifest = json.loads(manifest_bytes)
    except json.JSONDecodeError as error:
        raise ValueError(f"Release {tag} manifest is not valid JSON") from error
    if not isinstance(manifest, dict):
        raise ValueError(f"Release {tag} manifest must be a JSON object")
    if kind == "cli":
        asset = verify_release.validate_manifest(manifest, tag, source_commit)
    elif kind == "desktop":
        asset = verify_release.validate_desktop_manifest(manifest, tag, source_commit)
    else:
        raise ValueError(f"Unsupported asset kind: {kind}")
    if asset.get("sha256") != expected_asset_sha:
        raise ValueError(f"Release {tag} manifest {kind} digest does not match GitHub metadata")
    return True


def validate_cli_manifest_live(release: dict[str, object], tag: str) -> bool:
    expected_sha = asset_sha256(release, CLI_ASSET_NAME)
    if expected_sha is None:
        return False
    try:
        return _download_and_validate_manifest(release, tag, "cli", expected_sha)
    except ValueError as error:
        print(f"Skipping CLI candidate {tag}: {error}", file=sys.stderr)
        return False


def validate_desktop_manifest_live(release: dict[str, object], tag: str) -> bool:
    version = tag.removeprefix("v")
    expected_sha = asset_sha256(release, desktop_asset_name(version))
    if expected_sha is None:
        return False
    try:
        return _download_and_validate_manifest(release, tag, "desktop", expected_sha)
    except ValueError as error:
        print(f"Skipping Desktop candidate {tag}: {error}", file=sys.stderr)
        return False


def _download_url(tag: str, asset_name: str) -> str:
    return f"https://github.com/veasel-labs/veasel/releases/download/{tag}/{asset_name}"


def _build_pr_metadata(result: dict[str, object]) -> tuple[str, str]:
    cli_update = bool(result["cli_update"])
    desktop_update = bool(result["desktop_update"])
    cli_tag = str(result["cli_tag"])
    desktop_tag = str(result["desktop_tag"])
    if cli_update and desktop_update:
        if cli_tag == desktop_tag:
            return (
                f"chore: update Veasel Code to {cli_tag}",
                f"automation/cask-update-{cli_tag}-",
            )
        return (
            f"chore: update Veasel Code to {cli_tag} and Desktop to {desktop_tag}",
            f"automation/cask-update-{cli_tag}-desktop-{desktop_tag}-",
        )
    if cli_update:
        return (
            f"chore: update Veasel Code to {cli_tag}",
            f"automation/cask-update-{cli_tag}-",
        )
    if desktop_update:
        return (
            f"chore: update Veasel Desktop to {desktop_tag}",
            f"automation/cask-update-desktop-{desktop_tag}-",
        )
    return ("", "")


def _empty_result() -> dict[str, object]:
    return {
        "cli_tag": "",
        "cli_version": "",
        "cli_url": "",
        "cli_expected_sha": "",
        "cli_update": False,
        "desktop_tag": "",
        "desktop_version": "",
        "desktop_url": "",
        "desktop_expected_sha": "",
        "desktop_update": False,
        "already_current": True,
        "pr_title": "",
        "branch_prefix": "",
    }


def _resolve_single_kind(
    candidates: list[dict[str, object]],
    kind: str,
    current_version: str,
    current_sha: str,
    validator: ManifestValidator | None,
) -> dict[str, object]:
    current_tuple = parse_version(current_version)
    for release in candidates:
        tag = str(release["tag_name"])
        version = tag.removeprefix("v")
        candidate_tuple = parse_version(version)
        if candidate_tuple < current_tuple:
            # Sorted descending: no remaining release can be >= current_version.
            break
        if asset_sha256(release, MANIFEST_ASSET_NAME) is None:
            continue
        asset_name = CLI_ASSET_NAME if kind == "cli" else desktop_asset_name(version)
        expected_sha = asset_sha256(release, asset_name)
        if expected_sha is None:
            continue
        if candidate_tuple == current_tuple and expected_sha == current_sha:
            return {
                "tag": tag,
                "version": version,
                "url": _download_url(tag, asset_name),
                "expected_sha": expected_sha,
                "update": False,
            }
        if validator is not None and not validator(release, tag):
            continue
        return {
            "tag": tag,
            "version": version,
            "url": _download_url(tag, asset_name),
            "expected_sha": expected_sha,
            "update": True,
        }
    return {
        "tag": "",
        "version": "",
        "url": "",
        "expected_sha": "",
        "update": False,
    }


def resolve_releases(
    releases: list[dict[str, object]],
    current_cli_version: str,
    current_cli_sha: str,
    current_desktop_version: str,
    current_desktop_sha: str,
    *,
    input_tag: str = "",
    validate_cli_manifest: ManifestValidator | None = None,
    validate_desktop_manifest: ManifestValidator | None = None,
) -> dict[str, object]:
    """Resolve CLI and Desktop releases independently without downgrading."""
    result = _empty_result()

    if input_tag:
        if verify_release.TAG_PATTERN.fullmatch(input_tag) is None:
            raise ValueError(f"Unsupported Veasel release tag: {input_tag}")
        matching = [r for r in releases if r.get("tag_name") == input_tag]
        if len(matching) != 1:
            raise ValueError(f"Requested Veasel release {input_tag} was not found.")
        release = matching[0]
        if not is_immutable_published_release(release):
            raise ValueError(
                f"Veasel release {input_tag} is not an immutable published release."
            )
        version = input_tag.removeprefix("v")
        candidate_tuple = parse_version(version)
        has_manifest = asset_sha256(release, MANIFEST_ASSET_NAME) is not None
        cli_sha = asset_sha256(release, CLI_ASSET_NAME) if has_manifest else None
        desktop_sha = (
            asset_sha256(release, desktop_asset_name(version)) if has_manifest else None
        )

        found_any = False
        if cli_sha is not None:
            if candidate_tuple < parse_version(current_cli_version):
                raise ValueError(
                    f"Refusing to downgrade veasel-code from {current_cli_version} to {version}."
                )
            cli_valid = (
                True
                if validate_cli_manifest is None
                else validate_cli_manifest(release, input_tag)
            )
            if cli_valid:
                found_any = True
                result["cli_tag"] = input_tag
                result["cli_version"] = version
                result["cli_url"] = _download_url(input_tag, CLI_ASSET_NAME)
                result["cli_expected_sha"] = cli_sha
                result["cli_update"] = not (
                    version == current_cli_version and cli_sha == current_cli_sha
                )

        if desktop_sha is not None:
            if candidate_tuple < parse_version(current_desktop_version):
                raise ValueError(
                    f"Refusing to downgrade veasel-desktop from {current_desktop_version} to {version}."
                )
            desktop_valid = (
                True
                if validate_desktop_manifest is None
                else validate_desktop_manifest(release, input_tag)
            )
            if desktop_valid:
                found_any = True
                name = desktop_asset_name(version)
                result["desktop_tag"] = input_tag
                result["desktop_version"] = version
                result["desktop_url"] = _download_url(input_tag, name)
                result["desktop_expected_sha"] = desktop_sha
                result["desktop_update"] = not (
                    version == current_desktop_version and desktop_sha == current_desktop_sha
                )

        if not found_any:
            raise ValueError(
                f"Veasel release {input_tag} has no verified macOS CLI or Desktop assets."
            )
    else:
        candidates = [r for r in releases if is_immutable_published_release(r)]
        candidates.sort(
            key=lambda r: parse_version(str(r["tag_name"])),
            reverse=True,
        )
        cli = _resolve_single_kind(
            candidates,
            "cli",
            current_cli_version,
            current_cli_sha,
            validate_cli_manifest,
        )
        desktop = _resolve_single_kind(
            candidates,
            "desktop",
            current_desktop_version,
            current_desktop_sha,
            validate_desktop_manifest,
        )
        result["cli_tag"] = cli["tag"]
        result["cli_version"] = cli["version"]
        result["cli_url"] = cli["url"]
        result["cli_expected_sha"] = cli["expected_sha"]
        result["cli_update"] = cli["update"]
        result["desktop_tag"] = desktop["tag"]
        result["desktop_version"] = desktop["version"]
        result["desktop_url"] = desktop["url"]
        result["desktop_expected_sha"] = desktop["expected_sha"]
        result["desktop_update"] = desktop["update"]

    result["already_current"] = not (result["cli_update"] or result["desktop_update"])
    pr_title, branch_prefix = _build_pr_metadata(result)
    result["pr_title"] = pr_title
    result["branch_prefix"] = branch_prefix
    return result


def fetch_releases(*, input_tag: str = "", per_page: int = DEFAULT_PER_PAGE) -> list[dict[str, object]]:
    if input_tag:
        if verify_release.TAG_PATTERN.fullmatch(input_tag) is None:
            raise ValueError(f"Unsupported Veasel release tag: {input_tag}")
        data = json.loads(
            verify_release.request(
                f"{verify_release.API}/releases/tags/{quote(input_tag, safe='')}"
            )
        )
        if not isinstance(data, dict):
            raise ValueError(f"Unexpected GitHub API response for tag {input_tag}")
        return [data]
    data = json.loads(
        verify_release.request(f"{verify_release.API}/releases?per_page={per_page}")
    )
    if not isinstance(data, list):
        raise ValueError("Unexpected GitHub API response for releases list")
    return [item for item in data if isinstance(item, dict)]


def write_github_output(output_path: Path, result: dict[str, object]) -> None:
    lines = []
    for key, value in result.items():
        if isinstance(value, bool):
            formatted = "true" if value else "false"
        else:
            formatted = str(value)
        lines.append(f"{key}={formatted}")
    with output_path.open("a", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli-cask", type=Path, default=Path("Casks/veasel-code.rb"))
    parser.add_argument("--desktop-cask", type=Path, default=Path("Casks/veasel-desktop.rb"))
    parser.add_argument("--input-tag", default="")
    parser.add_argument("--per-page", type=int, default=DEFAULT_PER_PAGE)
    parser.add_argument("--github-output", type=Path, default=None)
    args = parser.parse_args()

    cli_version, cli_sha = read_cask_metadata(args.cli_cask)
    desktop_version, desktop_sha = read_cask_metadata(args.desktop_cask)
    releases = fetch_releases(input_tag=args.input_tag.strip(), per_page=args.per_page)
    result = resolve_releases(
        releases,
        cli_version,
        cli_sha,
        desktop_version,
        desktop_sha,
        input_tag=args.input_tag.strip(),
        validate_cli_manifest=validate_cli_manifest_live,
        validate_desktop_manifest=validate_desktop_manifest_live,
    )
    if args.github_output is not None:
        write_github_output(args.github_output, result)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
