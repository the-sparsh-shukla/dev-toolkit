#!/usr/bin/env python3
"""Generate strong random passwords using the cryptographically secure `secrets` module."""

from __future__ import annotations

import argparse
import secrets
import string
import sys

AMBIGUOUS = set("l1IO0")


def _filter_chars(chars: str, exclude_ambiguous: bool) -> str:
    if exclude_ambiguous:
        return "".join(c for c in chars if c not in AMBIGUOUS)
    return chars


def build_groups(
    *,
    use_symbols: bool = True,
    use_digits: bool = True,
    exclude_ambiguous: bool = False,
) -> list[str]:
    groups = [
        _filter_chars(string.ascii_lowercase, exclude_ambiguous),
        _filter_chars(string.ascii_uppercase, exclude_ambiguous),
    ]
    if use_digits:
        groups.append(_filter_chars(string.digits, exclude_ambiguous))
    if use_symbols:
        groups.append(_filter_chars(string.punctuation, exclude_ambiguous))
    return [g for g in groups if g]


def generate_password(
    length: int = 16,
    *,
    use_symbols: bool = True,
    use_digits: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    groups = build_groups(
        use_symbols=use_symbols,
        use_digits=use_digits,
        exclude_ambiguous=exclude_ambiguous,
    )
    if len(groups) > length:
        raise ValueError("length is too short for the enabled character groups")
    alphabet = "".join(groups)
    chars = [secrets.choice(group) for group in groups]
    chars.extend(secrets.choice(alphabet) for _ in range(length - len(groups)))
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate strong random passwords.")
    parser.add_argument("-l", "--length", type=int, default=16, help="Password length (default: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="How many passwords to generate (default: 1)")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude punctuation symbols")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument(
        "--no-ambiguous",
        action="store_true",
        help="Exclude ambiguous characters such as l, 1, I, O, 0",
    )
    args = parser.parse_args(argv)

    if 4 > args.length:
        print("error: length must be at least 4", file=sys.stderr)
        return 2
    if 1 > args.count:
        print("error: count must be at least 1", file=sys.stderr)
        return 2

    for _ in range(args.count):
        try:
            print(
                generate_password(
                    args.length,
                    use_symbols=not args.no_symbols,
                    use_digits=not args.no_digits,
                    exclude_ambiguous=args.no_ambiguous,
                )
            )
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
