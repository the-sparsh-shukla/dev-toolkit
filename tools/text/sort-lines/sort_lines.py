#!/usr/bin/env python3
"""Sort lines of text, with optional de-duplication and counting."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

_LEADING_NUMBER = re.compile(r"^\s*[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?")


def _sort_key(line: str, *, numeric: bool, ignore_case: bool):
    if numeric:
        match = _LEADING_NUMBER.match(line)
        value = float(match.group(0)) if match else 0.0
        return (value, line.casefold() if ignore_case else line)
    return (line.casefold() if ignore_case else line,)


def _dedupe_key(line: str, *, numeric: bool, ignore_case: bool):
    if numeric:
        match = _LEADING_NUMBER.match(line)
        return float(match.group(0)) if match else 0.0
    return line.casefold() if ignore_case else line


def process_lines(text: str, *, unique: bool = False, reverse: bool = False, numeric: bool = False, ignore_case: bool = False, counts: bool = False) -> str:
    """Return *text* with its lines sorted.

    ``counts`` implies ``unique`` and prefixes each surviving line with how
    many times it occurred. De-duplication follows the sort key, so with
    ``ignore_case`` the first spelling wins, and with ``numeric`` lines
    whose numbers are equal count as duplicates.
    """
    lines = str(text).splitlines()
    if not lines:
        return ""
    lines.sort(key=lambda line: _sort_key(line, numeric=numeric, ignore_case=ignore_case), reverse=reverse)

    need_unique = unique or counts
    grouped: list[list] = []  # [kept_line, count]
    for line in lines:
        if need_unique and grouped and _dedupe_key(line, numeric=numeric, ignore_case=ignore_case) == _dedupe_key(grouped[-1][0], numeric=numeric, ignore_case=ignore_case):
            grouped[-1][1] += 1
        else:
            grouped.append([line, 1])

    if counts:
        width = len(str(max(count for _, count in grouped)))
        output = [f"{count:>{width}} {line}" for line, count in grouped]
    else:
        output = [line for line, _ in grouped]
    return "\n".join(output) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sort lines of text, like a small combined sort/uniq.")
    parser.add_argument("file", nargs="?", help="Text file to process (default: stdin)")
    parser.add_argument("-u", "--unique", action="store_true", help="Drop duplicate lines")
    parser.add_argument("-r", "--reverse", action="store_true", help="Reverse the sort order")
    parser.add_argument("-n", "--numeric", action="store_true", help="Sort by leading numeric value")
    parser.add_argument("-i", "--ignore-case", action="store_true", help="Ignore case when sorting")
    parser.add_argument("-c", "--counts", action="store_true", help="Prefix each line with its count (implies --unique)")
    parser.add_argument("-o", "--output", help="Write result to this file instead of stdout")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    result = process_lines(text, unique=args.unique, reverse=args.reverse, numeric=args.numeric, ignore_case=args.ignore_case, counts=args.counts)
    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
    else:
        sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
