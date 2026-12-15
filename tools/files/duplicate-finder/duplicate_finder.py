#!/usr/bin/env python3
"""Find duplicate files in a folder tree by size, then by content hash."""
from __future__ import annotations
import argparse
import hashlib
from collections import defaultdict
from pathlib import Path


def hash_file(path: Path, *, chunk_size: int = 8192) -> str:
    hasher = hashlib.sha256()
    with Path(path).open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def _same_size_groups(directory: Path, min_size: int) -> dict[int, list[Path]]:
    groups: dict[int, list[Path]] = defaultdict(list)
    for path in directory.rglob("*"):
        if not path.is_file() or path.name.startswith("."):
            continue
        try:
            size = path.stat().st_size
        except OSError:
            continue
        if size >= min_size:
            groups[size].append(path)
    return groups


def find_duplicates(directory, *, min_size: int = 1) -> dict[str, list[Path]]:
    """Return {sha256: [paths]} for files with identical content, sorted by path."""
    directory = Path(directory)
    duplicates: dict[str, list[Path]] = {}
    for size, paths in sorted(_same_size_groups(directory, min_size).items()):
        if len(paths) < 2:
            continue
        by_hash: dict[str, list[Path]] = defaultdict(list)
        for path in paths:
            try:
                by_hash[hash_file(path)].append(path)
            except OSError:
                continue
        for digest, dupes in by_hash.items():
            if len(dupes) > 1:
                duplicates[digest] = sorted(dupes)
    return duplicates


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Find duplicate files by content.")
    parser.add_argument("directory", help="Folder to scan (recursively)")
    parser.add_argument("--min-size", type=int, default=1, help="Ignore files smaller than this many bytes (default: 1)")
    args = parser.parse_args(argv)
    root = Path(args.directory)
    if not root.is_dir():
        print(f"error: not a folder: {root}")
        return 2
    duplicates = find_duplicates(root, min_size=args.min_size)
    if not duplicates:
        print("No duplicates found.")
        return 0
    total = 0
    for digest, paths in sorted(duplicates.items()):
        size = paths[0].stat().st_size
        wasted = size * (len(paths) - 1)
        total += wasted
        print(f"{digest}  ({size} bytes, {len(paths)} copies, {wasted} wasted bytes)")
        for path in paths:
            print(f"  {path}")
    print(f"\n{len(duplicates)} duplicate sets, {total} wasted bytes in extra copies.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
