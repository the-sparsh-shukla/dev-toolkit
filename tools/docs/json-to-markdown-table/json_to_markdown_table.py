#!/usr/bin/env python3
"""Turn a JSON array of objects into a Markdown table.

Columns are the union of all object keys in first-seen order (or the
--columns list when given). Missing keys and nulls become empty cells,
nested values are written as compact JSON, and pipes/newlines inside
text are escaped so the table cannot break.
"""
from __future__ import annotations

import argparse
import json
import sys


def _cell(value) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (dict, list)):
        text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    else:
        text = str(value)
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ").replace("\r", " ")


def _columns_of(rows, columns):
    if columns:
        return list(columns)
    seen = []
    for row in rows:
        for key in row:
            if key not in seen:
                seen.append(key)
    return seen


def json_to_markdown_table(data, columns=None) -> str:
    """Render a list of objects (or one object) as a Markdown table."""
    if isinstance(data, dict):
        rows = [data]
    elif isinstance(data, list):
        rows = data
    else:
        raise ValueError("top-level JSON must be an object or a list of objects")
    if any(not isinstance(row, dict) for row in rows):
        raise ValueError("every row must be a JSON object")
    cols = _columns_of(rows, columns)
    if not cols:
        raise ValueError("nothing to tabulate: no keys found")
    lines = [
        "| " + " | ".join(_cell(str(c)) for c in cols) + " |",
        "| " + " | ".join("---" for _ in cols) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(_cell(row.get(c)) for c in cols) + " |")
    return "\n".join(lines)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Convert JSON objects to a Markdown table.")
    p.add_argument("path", nargs="?", default="-", help="JSON file to read, or - for stdin (default)")
    p.add_argument("--columns", help="Comma-separated column list/order instead of guessing from the data")
    args = p.parse_args(argv)
    try:
        text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
        cols = [c.strip() for c in args.columns.split(",")] if args.columns else None
        print(json_to_markdown_table(json.loads(text), columns=cols))
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
