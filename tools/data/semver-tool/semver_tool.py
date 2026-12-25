#!/usr/bin/env python3
"""Parse, compare, and bump semantic versions."""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass

_IDENT = r"[0-9A-Za-z-]+"
_VERSION_RE = re.compile(
    rf"^v?(?P<major>0|[1-9]\d*)\.(?P<minor>0|[1-9]\d*)\.(?P<patch>0|[1-9]\d*)"
    rf"(?:-(?P<prerelease>{_IDENT}(?:\.{_IDENT})*))?"
    rf"(?:\+(?P<build>{_IDENT}(?:\.{_IDENT})*))?$"
)


@dataclass(frozen=True)
class Version:
    major: int
    minor: int
    patch: int
    prerelease: tuple = ()
    build: tuple = ()

    def __str__(self) -> str:
        text = f"{self.major}.{self.minor}.{self.patch}"
        if self.prerelease:
            text += "-" + ".".join(str(p) for p in self.prerelease)
        if self.build:
            text += "+" + ".".join(str(b) for b in self.build)
        return text


def parse_version(text: str) -> Version:
    """Parse a strict semver string (an optional leading ``v`` is allowed)."""
    raw = str(text or "").strip()
    match = _VERSION_RE.match(raw)
    if not match:
        raise ValueError(f"invalid semantic version: {text!r}")
    prerelease = []
    for ident in (match.group("prerelease") or "").split("."):
        if not ident:
            continue
        if ident.isdigit():
            if len(ident) > 1 and ident.startswith("0"):
                raise ValueError(f"numeric prerelease identifier has a leading zero: {ident!r}")
            prerelease.append(int(ident))
        else:
            prerelease.append(ident)
    build = tuple(part for part in (match.group("build") or "").split(".") if part)
    return Version(int(match.group("major")), int(match.group("minor")), int(match.group("patch")), tuple(prerelease), build)


def _compare_identifiers(left, right) -> int:
    if left == right:
        return 0
    left_num, right_num = isinstance(left, int), isinstance(right, int)
    if left_num and right_num:
        return -1 if left < right else 1
    if left_num:  # numeric identifiers have lower precedence than alphanumeric ones
        return -1
    if right_num:
        return 1
    return -1 if str(left) < str(right) else 1


def compare_versions(left: str, right: str) -> int:
    """Return -1, 0, or 1 as *left* is less than, equal to, or greater than *right*.

    Build metadata is ignored, following the semver specification.
    """
    a, b = parse_version(left), parse_version(right)
    for x, y in ((a.major, b.major), (a.minor, b.minor), (a.patch, b.patch)):
        if x != y:
            return -1 if x < y else 1
    if not a.prerelease and not b.prerelease:
        return 0
    if not a.prerelease:
        return 1
    if not b.prerelease:
        return -1
    for x, y in zip(a.prerelease, b.prerelease):
        outcome = _compare_identifiers(x, y)
        if outcome:
            return outcome
    if len(a.prerelease) == len(b.prerelease):
        return 0
    return -1 if len(a.prerelease) < len(b.prerelease) else 1


def bump_version(text: str, part: str = "patch") -> str:
    """Bump one part of a version, resetting the parts after it and dropping metadata."""
    version = parse_version(text)
    if part == "major":
        bumped = Version(version.major + 1, 0, 0)
    elif part == "minor":
        bumped = Version(version.major, version.minor + 1, 0)
    elif part == "patch":
        bumped = Version(version.major, version.minor, version.patch + 1)
    else:
        raise ValueError(f"part must be major, minor, or patch: {part!r}")
    return str(bumped)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Parse, compare, and bump semantic versions.")
    parser.add_argument("action", choices=["compare", "bump", "check"], help="What to do")
    parser.add_argument("versions", nargs="+", help="Version(s) to work on")
    parser.add_argument("--part", choices=["major", "minor", "patch"], default="patch", help="Part to bump (default: patch)")
    args = parser.parse_args(argv)
    try:
        if args.action == "check":
            if len(args.versions) != 1:
                raise ValueError("check takes exactly one version")
            print(f"{parse_version(args.versions[0])} is valid")
        elif args.action == "compare":
            if len(args.versions) != 2:
                raise ValueError("compare takes exactly two versions")
            left, right = args.versions
            outcome = compare_versions(left, right)
            symbol = "<" if outcome < 0 else ">" if outcome > 0 else "="
            print(f"{left} {symbol} {right}")
        else:
            if len(args.versions) != 1:
                raise ValueError("bump takes exactly one version")
            print(bump_version(args.versions[0], args.part))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
