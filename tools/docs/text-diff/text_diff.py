#!/usr/bin/env python3
"""Show a unified diff between two text files, plus a change summary."""
from __future__ import annotations
import argparse, difflib
from pathlib import Path

def diff_text(old: str, new: str, from_name: str = "old", to_name: str = "new") -> str:
    old_lines = old.splitlines(keepends=True); new_lines = new.splitlines(keepends=True)
    diff = difflib.unified_diff(old_lines, new_lines, fromfile=from_name, tofile=to_name)
    return "".join(diff)

def diff_stats(old: str, new: str) -> dict:
    matcher = difflib.SequenceMatcher(a=old.splitlines(), b=new.splitlines())
    added = removed = unchanged = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal": unchanged += i2 - i1
        elif tag == "insert": added += j2 - j1
        elif tag == "delete": removed += i2 - i1
        elif tag == "replace": removed += i2 - i1; added += j2 - j1
    return {"added": added, "removed": removed, "unchanged": unchanged}

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Compare two text files and print a unified diff. Exit code 1 means the files differ.")
    p.add_argument("old_file", help="First (original) file")
    p.add_argument("new_file", help="Second (modified) file")
    p.add_argument("--stats-only", action="store_true", help="Print only added/removed/unchanged counts")
    a = p.parse_args(argv)
    try:
        old = Path(a.old_file).read_text(encoding="utf-8")
        new = Path(a.new_file).read_text(encoding="utf-8")
    except OSError as e: print(f"error: {e}"); return 2
    stats = diff_stats(old, new)
    if a.stats_only: print(f"added: {stats['added']}  removed: {stats['removed']}  unchanged: {stats['unchanged']}")
    else:
        out = diff_text(old, new, a.old_file, a.new_file)
        if out: print(out, end="")
        else: print("files are identical")
    return 1 if (stats["added"] or stats["removed"]) else 0

if __name__ == "__main__": raise SystemExit(main())
