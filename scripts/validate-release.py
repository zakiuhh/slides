#!/usr/bin/env python3
"""Fail a manual release if versioning or the Claude skill archive is invalid."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from typing import NoReturn

ROOT = Path(__file__).resolve().parents[1]
VERSION_FILE = ROOT / "VERSION"
ARCHIVE_FILE = ROOT / "dist" / "slides.SKILL"
SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\Z")
REQUIRED_FILES = (
    "SKILL.md",
    "STYLE_PRESETS.md",
    "animation-patterns.md",
    "design-review-checklist.md",
    "design-sense.md",
    "html-template.md",
    "responsive-accessibility-checklist.md",
    "viewport-base.css",
    "LICENSE",
    "scripts/deploy.sh",
    "scripts/export-pdf.sh",
    "scripts/extract-pptx.py",
    "scripts/preview-qa.mjs",
)
INVALID_PATH_CHARACTERS = set('<>:"|?*')


def fail(message: str) -> NoReturn:
    raise ValueError(message)


def parse_version(value: str, source: str) -> tuple[int, int, int]:
    match = SEMVER.fullmatch(value)
    if not match:
        fail(f"{source} must be a stable semantic version like 1.2.3; found {value!r}.")
    major, minor, patch = (int(part) for part in match.groups())
    return major, minor, patch


def source_files() -> dict[str, Path]:
    files: dict[str, Path] = {}
    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            fail(f"Required release source is missing: {relative}")
        files[f"slides/{relative}"] = path

    template_root = ROOT / "bold-template-pack"
    if not template_root.is_dir():
        fail("Required release source is missing: bold-template-pack/")
    for path in sorted(template_root.rglob("*")):
        if path.is_file():
            relative = path.relative_to(ROOT).as_posix()
            files[f"slides/{relative}"] = path
    return files


def validate_archive(expected_files: dict[str, Path]) -> None:
    if not ARCHIVE_FILE.is_file():
        fail(f"Release asset is missing: {ARCHIVE_FILE.relative_to(ROOT)}")

    try:
        with zipfile.ZipFile(ARCHIVE_FILE) as archive:
            corrupt = archive.testzip()
            if corrupt:
                fail(f"ZIP integrity check failed at {corrupt!r}.")

            names: set[str] = set()
            actual_files: set[str] = set()
            for entry in archive.infolist():
                name = entry.filename
                if "\\" in name or not name.startswith("slides/"):
                    fail(f"Unsafe or unexpected ZIP path: {name!r}")
                clean_name = name[:-1] if entry.is_dir() and name.endswith("/") else name
                parts = clean_name.split("/")
                if any(part in ("", ".", "..") for part in parts):
                    fail(f"Unsafe ZIP path component in {name!r}.")
                if any(
                    ord(character) < 32 or character in INVALID_PATH_CHARACTERS
                    for part in parts
                    for character in part
                ):
                    fail(f"ZIP path contains unsupported characters: {name!r}")
                if name in names:
                    fail(f"Duplicate ZIP entry: {name!r}")
                names.add(name)
                if not entry.is_dir():
                    actual_files.add(name)

            expected_names = set(expected_files)
            missing = sorted(expected_names - actual_files)
            extra = sorted(actual_files - expected_names)
            if missing or extra:
                details = []
                if missing:
                    details.append(f"missing files: {missing}")
                if extra:
                    details.append(f"unexpected files: {extra}")
                fail("Skill archive contents do not match the release sources (" + "; ".join(details) + ").")

            for name, source in expected_files.items():
                if archive.read(name) != source.read_bytes():
                    fail(f"Packaged file differs from its source: {name}")

            skill_text = archive.read("slides/SKILL.md").decode("utf-8")
            normalized_skill_text = skill_text.replace("\r\n", "\n")
            if not normalized_skill_text.startswith("---\nname: slides\n"):
                fail("The packaged SKILL.md must declare the skill name 'slides'.")
    except zipfile.BadZipFile as error:
        fail(f"Release asset is not a valid ZIP archive: {error}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--previous-tag",
        default="",
        help="latest published stable release tag, such as v1.2.3",
    )
    args = parser.parse_args()

    try:
        version = VERSION_FILE.read_text(encoding="utf-8").strip()
        current_version = parse_version(version, "VERSION")
        if args.previous_tag:
            if not args.previous_tag.startswith("v"):
                fail(f"Previous release tag must start with 'v': {args.previous_tag!r}")
            previous_version = parse_version(args.previous_tag[1:], "previous release tag")
            if current_version <= previous_version:
                fail(
                    f"VERSION {version} must be newer than the previous release "
                    f"{args.previous_tag}."
                )
        expected_files = source_files()
        validate_archive(expected_files)
    except (OSError, ValueError, UnicodeDecodeError) as error:
        print(f"Release preflight failed: {error}", file=sys.stderr)
        return 1

    print(
        f"Release preflight passed for v{version}: "
        f"{len(expected_files)} package files match the sources and ZIP paths are safe."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
