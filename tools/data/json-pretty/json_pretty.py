#!/usr/bin/env python3
"""Pretty-print, validate, or minify JSON from a file or stdin."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def format_json(text: str, *, indent: int = 2, sort_keys: bool = False, minify: bool = False) -> str:
    """Parse *text* as JSON and return it formatted. Raises ValueError on bad JSON."""
    data = json.loads(text)
    if minify:
        return json.dumps(data, separators=(",", ":"), ensure_ascii=False, sort_keys=sort_keys)
    return json.dumps(data, indent=indent, ensure_ascii=False, sort_keys=sort_keys)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pretty-print or validate JSON.")
    parser.add_argument("file", nargs="?", help="JSON file to read (default: stdin)")
    parser.add_argument("-o", "--output", help="Write to this file instead of stdout")
    parser.add_argument("--indent", type=int, default=2, help="Indent size (default: 2)")
    parser.add_argument("--sort-keys", action="store_true", help="Sort object keys alphabetically")
    parser.add_argument("--minify", action="store_true", help="Output compact, single-line JSON")
    parser.add_argument("--check", action="store_true", help="Only validate; print OK or the error")
    args = parser.parse_args(argv)

    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2

    try:
        formatted = format_json(text, indent=args.indent, sort_keys=args.sort_keys, minify=args.minify)
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON: {exc}", file=sys.stderr)
        return 2

    if args.check:
        print("OK - valid JSON")
        return 0

    if args.output:
        Path(args.output).write_text(formatted + "\n", encoding="utf-8")
    else:
        print(formatted)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
