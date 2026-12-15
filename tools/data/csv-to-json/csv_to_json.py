#!/usr/bin/env python3
"""Convert CSV to JSON, with optional type inference for common values."""
from __future__ import annotations
import argparse
import csv
import io
import json
import math
import sys
from pathlib import Path


def infer_value(raw: str):
    """Infer int, float, or bool for a CSV cell; leave other text unchanged."""
    if raw == "":
        return ""
    lowered = raw.strip().lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    try:
        return int(raw)
    except ValueError:
        pass
    try:
        value = float(raw)
    except ValueError:
        return raw
    if math.isnan(value) or math.isinf(value):
        return raw
    return value


def convert_csv(text: str, *, delimiter: str = ",", infer_types: bool = True, indent: int = 2) -> str:
    """Convert CSV text with a header row into a JSON array of objects."""
    reader = csv.DictReader(io.StringIO(text), delimiter=delimiter)
    if reader.fieldnames is None:
        raise ValueError("CSV has no header row")
    if any(name is None or name.strip() == "" for name in reader.fieldnames):
        raise ValueError("CSV header contains an empty column name")
    rows = []
    for row in reader:
        converted = {}
        for key, value in row.items():
            if key is None:
                continue
            cell = value if value is not None else ""
            converted[key] = infer_value(cell) if infer_types else cell
        rows.append(converted)
    return json.dumps(rows, indent=indent, ensure_ascii=False)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert CSV to JSON.")
    parser.add_argument("file", nargs="?", help="CSV file to read (default: stdin)")
    parser.add_argument("-o", "--output", help="Write JSON to this file instead of stdout")
    parser.add_argument("--delimiter", default=",", help="CSV delimiter (default: ,)")
    parser.add_argument("--indent", type=int, default=2, help="JSON indent (default: 2)")
    parser.add_argument("--no-infer", action="store_true", help="Keep every value as a string")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    try:
        result = convert_csv(text, delimiter=args.delimiter, infer_types=not args.no_infer, indent=args.indent)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.output:
        Path(args.output).write_text(result + "\n", encoding="utf-8")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
