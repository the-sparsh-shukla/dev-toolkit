#!/usr/bin/env python3
"""Show a readable diff between two JSON values, key by key."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path


def _fmt(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def diff_values(old, new, path: str = "$") -> list[str]:
    """Return human-readable diff lines turning *old* into *new*."""
    lines: list[str] = []
    if isinstance(old, dict) and isinstance(new, dict):
        for key in sorted(set(old) | set(new)):
            child = f"{path}.{key}"
            if key not in old:
                lines.append(f"+ {child}: {_fmt(new[key])}")
            elif key not in new:
                lines.append(f"- {child}: {_fmt(old[key])}")
            else:
                lines.extend(diff_values(old[key], new[key], child))
        return lines
    if isinstance(old, list) and isinstance(new, list):
        for index in range(max(len(old), len(new))):
            child = f"{path}[{index}]"
            if index >= len(old):
                lines.append(f"+ {child}: {_fmt(new[index])}")
            elif index >= len(new):
                lines.append(f"- {child}: {_fmt(old[index])}")
            else:
                lines.extend(diff_values(old[index], new[index], child))
        return lines
    if old != new:
        lines.append(f"~ {path}: {_fmt(old)} -> {_fmt(new)}")
    return lines


def diff_json(old_text: str, new_text: str) -> list[str]:
    return diff_values(json.loads(old_text), json.loads(new_text))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Diff two JSON files.")
    parser.add_argument("old_file", help="Original JSON file")
    parser.add_argument("new_file", help="Updated JSON file")
    parser.add_argument("-o", "--output", help="Write the diff to this file instead of stdout")
    args = parser.parse_args(argv)
    try:
        old_text = Path(args.old_file).read_text(encoding="utf-8")
        new_text = Path(args.new_file).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    try:
        lines = diff_json(old_text, new_text)
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON: {exc}", file=sys.stderr)
        return 2
    result = "\n".join(lines) if lines else "No differences"
    if args.output:
        Path(args.output).write_text(result + "\n", encoding="utf-8")
    else:
        print(result)
    return 0 if lines else 0


if __name__ == "__main__":
    raise SystemExit(main())
