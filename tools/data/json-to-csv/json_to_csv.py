#!/usr/bin/env python3
"""Convert a JSON array of objects (or a single object) to CSV."""
from __future__ import annotations
import argparse, csv, io, json, sys
from pathlib import Path

def _cell(value):
    if value is None: return ""
    if isinstance(value, bool): return "true" if value else "false"
    if isinstance(value, (dict, list)): return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return value

def convert_json_to_csv(text: str, delimiter: str = ",") -> str:
    if len(delimiter) != 1: raise ValueError("delimiter must be a single character")
    data = json.loads(text)
    if isinstance(data, dict): rows = [data]
    elif isinstance(data, list):
        if not data: return ""
        if not all(isinstance(item, dict) for item in data): raise ValueError("JSON array items must be objects")
        rows = data
    else: raise ValueError("JSON input must be an object or an array of objects")
    fieldnames = []
    for row in rows:
        for key in row:
            if key not in fieldnames: fieldnames.append(key)
    if not fieldnames: return ""
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=fieldnames, delimiter=delimiter, lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    for row in rows: writer.writerow({key: _cell(row.get(key, "")) for key in fieldnames})
    return out.getvalue()

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Convert JSON to CSV.")
    parser.add_argument("input", nargs="?", help="JSON file to read (default: stdin)")
    parser.add_argument("--output", help="Write CSV to this file instead of stdout")
    parser.add_argument("--delimiter", default=",", help="CSV delimiter (default: ,)")
    args = parser.parse_args(argv)
    try:
        text = Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read()
        result = convert_json_to_csv(text, delimiter=args.delimiter)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    if args.output:
        try: Path(args.output).write_text(result, encoding="utf-8")
        except OSError as exc: print(f"error: cannot write {args.output}: {exc}", file=sys.stderr); return 2
    else: print(result, end="" if result.endswith("\n") or not result else "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
