#!/usr/bin/env python3
"""Organize files in a folder into category subfolders based on file type."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

CATEGORIES: dict[str, str] = {
    # Images
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images",
    ".svg": "Images", ".webp": "Images", ".bmp": "Images", ".ico": "Images",
    ".tiff": "Images", ".heic": "Images",
    # Documents
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents",
    ".txt": "Documents", ".md": "Documents", ".rtf": "Documents",
    ".xls": "Documents", ".xlsx": "Documents", ".csv": "Documents",
    ".ppt": "Documents", ".pptx": "Documents", ".odt": "Documents",
    # Audio
    ".mp3": "Audio", ".wav": "Audio", ".flac": "Audio", ".aac": "Audio",
    ".ogg": "Audio", ".m4a": "Audio",
    # Video
    ".mp4": "Video", ".mkv": "Video", ".avi": "Video", ".mov": "Video",
    ".wmv": "Video", ".webm": "Video",
    # Archives
    ".zip": "Archives", ".tar": "Archives", ".gz": "Archives", ".rar": "Archives",
    ".7z": "Archives", ".bz2": "Archives", ".xz": "Archives",
    # Code
    ".py": "Code", ".js": "Code", ".ts": "Code", ".java": "Code", ".c": "Code",
    ".cpp": "Code", ".h": "Code", ".html": "Code", ".css": "Code", ".json": "Code",
    ".sh": "Code",
}


def categorize(path: Path) -> str:
    """Return the category folder name for a file."""
    return CATEGORIES.get(path.suffix.lower(), "Others")


def unique_destination(destination: Path) -> Path:
    """Return a destination path that does not already exist."""
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(f"{destination.stem}_{counter}{destination.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def collect_files(directory: Path, recursive: bool = False) -> list[Path]:
    """Collect regular, non-hidden files in a directory."""
    iterator = directory.rglob("*") if recursive else directory.iterdir()
    files = []
    for path in sorted(iterator):
        if not path.is_file():
            continue
        if path.name.startswith("."):
            continue
        if recursive and any(part.startswith(".") for part in path.relative_to(directory).parts[:-1]):
            continue
        files.append(path)
    return files


def plan_moves(directory: Path, recursive: bool = False) -> list[tuple[Path, Path]]:
    """Build the list of (source, destination) moves without changing anything."""
    planned_destinations: set[Path] = set()
    moves: list[tuple[Path, Path]] = []
    for source in collect_files(directory, recursive=recursive):
        category = categorize(source)
        # Skip files already inside their category folder at the top level.
        if source.parent == directory / category:
            continue
        destination = unique_destination(directory / category / source.name)
        # Avoid two sources in one plan claiming the same destination.
        while destination in planned_destinations:
            counter = 1
            candidate = destination.with_name(f"{destination.stem}_{counter}{destination.suffix}")
            while candidate in planned_destinations or candidate.exists():
                counter += 1
                candidate = destination.with_name(f"{destination.stem}_{counter}{destination.suffix}")
            destination = candidate
        planned_destinations.add(destination)
        moves.append((source, destination))
    return moves


def organize(directory: Path, *, dry_run: bool = False, recursive: bool = False) -> list[tuple[Path, Path]]:
    """Move files into category folders, or just return the plan when dry_run is set."""
    moves = plan_moves(directory, recursive=recursive)
    if not dry_run:
        for source, destination in moves:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source), str(destination))
    return moves


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Organize files into folders by type.")
    parser.add_argument("directory", nargs="?", default=".", help="Folder to organize (default: current folder)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would move, without moving anything")
    parser.add_argument("--recursive", action="store_true", help="Also organize files in subfolders")
    args = parser.parse_args(argv)

    directory = Path(args.directory)
    if not directory.is_dir():
        print(f"error: not a folder: {directory}", file=sys.stderr)
        return 2

    moves = organize(directory, dry_run=args.dry_run, recursive=args.recursive)
    prefix = "[dry-run] " if args.dry_run else ""
    for source, destination in moves:
        print(f"{prefix}{source} -> {destination}")
    if not moves:
        print("Nothing to organize.")
    else:
        verb = "Would move" if args.dry_run else "Moved"
        print(f"{verb} {len(moves)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
