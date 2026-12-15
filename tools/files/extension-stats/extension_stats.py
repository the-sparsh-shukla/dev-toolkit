#!/usr/bin/env python3
"""Summarize a folder by file extension: counts and total bytes."""
from __future__ import annotations
import argparse, json
from collections import defaultdict
from pathlib import Path

NO_EXT = "[no extension]"

def _ext_key(p: Path) -> str:
    suffix = p.suffix.lower()
    return suffix[1:] if suffix else NO_EXT

def extension_stats(path) -> list[dict]:
    root = Path(path)
    if not root.exists(): raise ValueError(f"path does not exist: {root}")
    stats = defaultdict(lambda: {"extension": "", "count": 0, "total_bytes": 0})
    candidates = [root] if root.is_file() else [p for p in root.rglob("*") if p.is_file()]
    for p in candidates:
        try: s = p.stat().st_size
        except OSError: continue
        key = _ext_key(p); row = stats[key]; row["extension"] = key; row["count"] += 1; row["total_bytes"] += s
    return sorted(stats.values(), key=lambda r: (-r["count"], r["extension"]))

def sort_stats(rows: list[dict], by: str = "count") -> list[dict]:
    if by == "size": return sorted(rows, key=lambda r: (-r["total_bytes"], r["extension"]))
    return sorted(rows, key=lambda r: (-r["count"], r["extension"]))

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Break a folder down by file extension.")
    p.add_argument("path", nargs="?", default=".", help="Folder to summarize (default: current folder)")
    p.add_argument("--sort", choices=["count", "size"], default="count", help="Sort rows by file count or total size (default: count)")
    p.add_argument("--json", action="store_true", help="Print JSON instead of a table")
    a = p.parse_args(argv)
    try: rows = sort_stats(extension_stats(a.path), a.sort)
    except ValueError as e: print(f"error: {e}"); return 2
    if a.json: print(json.dumps(rows, indent=2))
    else:
        print(f"{'extension':<16} {'files':>6} {'bytes':>12}")
        for r in rows: print(f"{r['extension']:<16} {r['count']:>6} {r['total_bytes']:>12}")
    return 0

if __name__ == "__main__": raise SystemExit(main())
