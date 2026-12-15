#!/usr/bin/env python3
"""Search for text across files in a folder tree."""
from __future__ import annotations
import argparse
from pathlib import Path

def _matches_ext(p: Path, extensions) -> bool:
    if not extensions: return True
    wanted = {e.lower().lstrip(".") for e in extensions}
    return p.suffix.lower().lstrip(".") in wanted

def search_text(path, needle: str, ignore_case: bool = False, extensions=None) -> list[dict]:
    if not needle: raise ValueError("search text must not be empty")
    root = Path(path)
    if not root.exists(): raise ValueError(f"path does not exist: {root}")
    target = needle.lower() if ignore_case else needle
    files = [root] if root.is_file() else [p for p in root.rglob("*") if p.is_file()]
    results = []
    for p in sorted(files):
        if root.is_dir() and not _matches_ext(p, extensions): continue
        try: lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError: continue
        for i, line in enumerate(lines, 1):
            hay = line.lower() if ignore_case else line
            if target in hay: results.append({"path": str(p), "line_number": i, "line": line.strip()})
    return results

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Find lines containing text anywhere under a folder.")
    p.add_argument("text", help="Text to search for")
    p.add_argument("path", nargs="?", default=".", help="Folder or file to search (default: current folder)")
    p.add_argument("--ignore-case", action="store_true", help="Match regardless of letter case")
    p.add_argument("--ext", default="", help="Only search these extensions, comma separated, for example md,py")
    a = p.parse_args(argv)
    exts = [e for e in a.ext.split(",") if e.strip()] or None
    try: matches = search_text(a.path, a.text, ignore_case=a.ignore_case, extensions=exts)
    except ValueError as e: print(f"error: {e}"); return 2
    for m in matches: print(f"{m['path']}:{m['line_number']}: {m['line']}")
    print(f"{len(matches)} match(es)")
    return 0

if __name__ == "__main__": raise SystemExit(main())
