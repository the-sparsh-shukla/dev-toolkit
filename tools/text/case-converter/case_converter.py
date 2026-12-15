#!/usr/bin/env python3
"""Convert text between snake_case, kebab-case, camelCase, PascalCase, and more."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

STYLES = ["snake", "kebab", "camel", "pascal", "upper_snake", "title", "lower", "upper"]


def split_words(text: str) -> list[str]:
    """Split camelCase, snake_case, kebab-case, or spaced text into words."""
    spaced = re.sub(r"[-_]+", " ", text)
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", spaced)
    spaced = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", spaced)
    return [word for word in spaced.split() if word]


def convert(text: str, style: str = "snake") -> str:
    if style not in STYLES:
        raise ValueError(f"unknown style: {style} (choose from: {', '.join(STYLES)})")
    words = split_words(text)
    if not words:
        return ""
    lowered = [w.lower() for w in words]
    if style == "snake":
        return "_".join(lowered)
    if style == "kebab":
        return "-".join(lowered)
    if style == "upper_snake":
        return "_".join(w.upper() for w in words)
    if style == "camel":
        return lowered[0] + "".join(w.capitalize() for w in lowered[1:])
    if style == "pascal":
        return "".join(w.capitalize() for w in lowered)
    if style == "title":
        return " ".join(w.capitalize() for w in lowered)
    if style == "lower":
        return " ".join(lowered)
    return " ".join(w.upper() for w in words)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert text between naming styles.")
    parser.add_argument("text", nargs="+", help="Text to convert")
    parser.add_argument("--style", default="snake", choices=STYLES, help="Target style (default: snake)")
    parser.add_argument("--file", action="store_true", help="Treat TEXT as a file and convert each non-empty line")
    args = parser.parse_args(argv)
    if args.file:
        path = Path(" ".join(args.text))
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError as exc:
            print(f"error: cannot read {path}: {exc}", file=sys.stderr)
            return 2
        for line in lines:
            if line.strip():
                print(convert(line.strip(), args.style))
        return 0
    print(convert(" ".join(args.text), args.style))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
