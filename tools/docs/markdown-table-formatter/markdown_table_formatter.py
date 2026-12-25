#!/usr/bin/env python3
"""Turn CSV or TSV into an aligned Markdown table."""
from __future__ import annotations

import argparse
import csv
import io
import sys
from pathlib import Path


def _cell(value) -> str:
    text = str(value).replace("\r", " ").replace("\n", " ").strip()
    return text.replace("|", "\\|")


def format_table(rows, header: bool = True) -> str:
    """Format rows as a Markdown table.

    The first row is the header unless ``header`` is false, in which case
    generated ``Column 1``, ``Column 2``, ... headers are used. Ragged
    rows are padded with empty cells, and pipes in values are escaped.
    """
    materialized = [[_cell(value) for value in row] for row in rows]
    materialized = [row for row in materialized if any(row)]
    if not materialized:
        raise ValueError("no rows to format")
    width = max(len(row) for row in materialized)
    materialized = [row + [""] * (width - len(row)) for row in materialized]
    if header:
        head, body = materialized[0], materialized[1:]
    else:
        head, body = [f"Column {i + 1}" for i in range(width)], materialized

    widths = [max([len(head[i])] + [len(row[i]) for row in body] + [3]) for i in range(width)]

    def render(row) -> str:
        return "| " + " | ".join(row[i].ljust(widths[i]) for i in range(width)) + " |"

    lines = [render(head), "| " + " | ".join("-" * widths[i] for i in range(width)) + " |"]
    lines.extend(render(row) for row in body)
    return "\n".join(lines)


def from_delimited(text: str, delimiter: str = ",") -> list[list[str]]:
    """Parse delimited text (CSV by default) into rows, skipping blank lines."""
    try:
        rows = [row for row in csv.reader(io.StringIO(str(text or "")), delimiter=delimiter) if any(cell.strip() for cell in row)]
    except (csv.Error, TypeError) as exc:
        raise ValueError(f"invalid delimited input: {exc}") from exc
    if not rows:
        raise ValueError("no rows to format")
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Format CSV/TSV as an aligned Markdown table.")
    parser.add_argument("file", nargs="?", help="CSV/TSV file to read (default: stdin)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--tsv", action="store_true", help="Read tab-separated input")
    group.add_argument("--delimiter", help="Single-character delimiter to read (default: comma)")
    parser.add_argument("--no-header", action="store_true", help="Treat the first row as data and generate column headers")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    if args.tsv:
        delimiter = "\t"
    elif args.delimiter is not None:
        delimiter = "\t" if args.delimiter == r"\t" else args.delimiter
        if len(delimiter) != 1:
            print("error: --delimiter must be a single character (use --tsv for tabs)", file=sys.stderr)
            return 2
    else:
        delimiter = ","
    try:
        print(format_table(from_delimited(text, delimiter), header=not args.no_header))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
