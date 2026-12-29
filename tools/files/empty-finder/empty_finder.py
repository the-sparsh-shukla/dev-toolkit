#!/usr/bin/env python3
"""Find empty files and empty folders under a directory.

An empty folder means it contains no entries at all, hidden ones
included, so a folder holding only a dotfile is not reported.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


def find_empty(root, include_files: bool = True, include_dirs: bool = True):
    """Return {'files': [...], 'dirs': [...]} with paths relative to root, sorted."""
    root_path = Path(root)
    if not root_path.is_dir():
        raise ValueError(f"not a directory: {root}")
    empty_files, empty_dirs = [], []
    for dirpath, dirnames, filenames in os.walk(root_path):
        current = Path(dirpath)
        if include_dirs and not os.listdir(current):
            empty_dirs.append(current.relative_to(root_path).as_posix())
        if include_files:
            for name in filenames:
                path = current / name
                try:
                    if path.is_file() and path.stat().st_size == 0:
                        empty_files.append(path.relative_to(root_path).as_posix())
                except OSError:
                    continue
    return {"files": sorted(empty_files), "dirs": sorted(empty_dirs)}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Find empty files and empty folders.")
    p.add_argument("path", nargs="?", default=".", help="Directory to scan (default: current folder)")
    p.add_argument("--dirs-only", action="store_true", help="Only report empty folders")
    p.add_argument("--files-only", action="store_true", help="Only report empty files")
    args = p.parse_args(argv)
    try:
        result = find_empty(args.path, include_files=not args.dirs_only, include_dirs=not args.files_only)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    for rel in result["files"]:
        print(rel)
    for rel in result["dirs"]:
        print(rel + "/")
    if not result["files"] and not result["dirs"]:
        print("(nothing empty found)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
