#!/usr/bin/env python3
"""Rename many files at once: replace text, add a prefix/suffix, or add sequence numbers.

Dry-run by default: nothing changes unless you pass --apply, and a rename that would
overwrite an existing file is skipped instead of clobbering it.
"""
from __future__ import annotations
import argparse
import sys
from pathlib import Path


def new_name(path: Path, *, find: str = "", replace: str = "", prefix: str = "", suffix: str = "", index: int | None = None) -> str:
    stem = path.stem
    if find:
        stem = stem.replace(find, replace)
    if index is not None:
        stem = f"{stem}_{index}"
    return f"{prefix}{stem}{suffix}{path.suffix}"


def plan_renames(directory: Path, *, find: str = "", replace: str = "", prefix: str = "", suffix: str = "", add_index: bool = False, start: int = 1, extensions: set[str] | None = None) -> list[tuple[Path, Path]]:
    """Build (source, destination) pairs for files in *directory* (not recursive)."""
    directory = Path(directory)
    files = []
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.name.startswith("."):
            continue
        if extensions and path.suffix.lower() not in extensions:
            continue
        files.append(path)
    moves: list[tuple[Path, Path]] = []
    counter = start
    for source in files:
        target_name = new_name(
            source, find=find, replace=replace, prefix=prefix, suffix=suffix,
            index=counter if add_index else None,
        )
        counter += 1
        destination = source.parent / target_name
        if destination != source:
            moves.append((source, destination))
    return moves


def apply_renames(moves: list[tuple[Path, Path]]) -> tuple[list[tuple[Path, Path]], list[tuple[Path, Path]]]:
    """Perform renames, skipping any that would overwrite. Returns (done, skipped)."""
    done: list[tuple[Path, Path]] = []
    skipped: list[tuple[Path, Path]] = []
    planned: set[Path] = set()
    for source, destination in moves:
        if destination.exists() or destination in planned:
            skipped.append((source, destination))
            continue
        source.rename(destination)
        planned.add(destination)
        done.append((source, destination))
    return done, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bulk-rename files in a folder (dry-run unless --apply).")
    parser.add_argument("directory", help="Folder whose files to rename")
    parser.add_argument("--find", default="", help="Text in the file name to replace")
    parser.add_argument("--replace", default="", help="Replacement text (default: empty)")
    parser.add_argument("--prefix", default="", help="Prefix to add to each name")
    parser.add_argument("--suffix", default="", help="Suffix to add before the extension")
    parser.add_argument("--index", action="store_true", help="Add sequential numbers (_1, _2, ...)")
    parser.add_argument("--start", type=int, default=1, help="First sequence number (default: 1)")
    parser.add_argument("--ext", action="append", help="Only rename files with this extension, e.g. --ext .txt (repeatable)")
    parser.add_argument("--apply", action="store_true", help="Actually rename (default is a dry-run preview)")
    args = parser.parse_args(argv)
    directory = Path(args.directory)
    if not directory.is_dir():
        print(f"error: not a folder: {directory}", file=sys.stderr)
        return 2
    extensions = {e.lower() if e.startswith(".") else "." + e.lower() for e in args.ext} if args.ext else None
    moves = plan_renames(directory, find=args.find, replace=args.replace, prefix=args.prefix, suffix=args.suffix, add_index=args.index, start=args.start, extensions=extensions)
    if not moves:
        print("Nothing to rename.")
        return 0
    print("Dry run - pass --apply to do this:" if not args.apply else "Renaming:")
    for source, destination in moves:
        print(f"  {source.name} -> {destination.name}")
    if args.apply:
        done, skipped = apply_renames(moves)
        for source, destination in skipped:
            print(f"Skipped (destination exists): {source.name} -> {destination.name}", file=sys.stderr)
        print(f"Renamed {len(done)} file(s), skipped {len(skipped)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
