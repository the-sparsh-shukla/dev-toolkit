#!/usr/bin/env python3
"""Convert TOML to JSON. Dates and times become ISO 8601 strings."""
from __future__ import annotations

import argparse
import json
import sys

try:
    import tomllib
except ModuleNotFoundError:  # Python < 3.11 has no tomllib in the stdlib
    tomllib = None


def _json_default(obj):
    isoformat = getattr(obj, "isoformat", None)
    if callable(isoformat):
        return isoformat()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def toml_to_data(text: str):
    """Parse TOML text into plain Python data (dicts, lists, scalars, dates)."""
    if tomllib is None:
        raise RuntimeError("tomllib is part of the standard library from Python 3.11 onwards")
    return tomllib.loads(text)


def convert(text: str, indent: int = 2, sort_keys: bool = False) -> str:
    """Convert TOML text to a JSON string."""
    return json.dumps(
        toml_to_data(text), indent=indent, sort_keys=sort_keys,
        default=_json_default, ensure_ascii=False,
    )


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Convert TOML to JSON.")
    p.add_argument("path", nargs="?", default="-", help="TOML file to read, or - for stdin (default)")
    p.add_argument("-o", "--output", help="Write to this file instead of stdout")
    p.add_argument("--indent", type=int, default=2, help="JSON indent in spaces (default: 2)")
    p.add_argument("--sort-keys", action="store_true", help="Sort object keys alphabetically")
    args = p.parse_args(argv)
    try:
        text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
        result = convert(text, indent=args.indent, sort_keys=args.sort_keys)
    except (OSError, ValueError, RuntimeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(result + "\n")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
