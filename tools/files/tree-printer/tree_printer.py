#!/usr/bin/env python3
"""Print a directory tree: folders first, then files, each block sorted.

Hidden entries (dotfiles) are skipped unless --hidden is given, and
--max-depth limits how deep the walk goes. Symlinked directories are
listed but not followed, so link loops cannot hang the tool.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


def _visible(entry, include_hidden: bool) -> bool:
    return include_hidden or not entry.name.startswith(".")


def tree_lines(root, max_depth=None, include_hidden: bool = False):
    """Return the tree under root as a list of display lines."""
    root_path = Path(root)
    if not root_path.is_dir():
        raise ValueError(f"not a directory: {root}")
    if max_depth is not None and max_depth < 1:
        raise ValueError("max_depth must be at least 1")
    lines = [root_path.name or str(root_path)]

    def walk(directory: Path, prefix: str, depth: int):
        try:
            entries = sorted(os.scandir(directory), key=lambda e: e.name)
        except OSError:
            return
        visible = [e for e in entries if _visible(e, include_hidden)]
        ordered = sorted(visible, key=lambda e: (not e.is_dir(follow_symlinks=False), e.name.lower()))
        for index, entry in enumerate(ordered):
            last = index == len(ordered) - 1
            branch = "└── " if last else "├── "
            is_dir = entry.is_dir(follow_symlinks=False)
            suffix = "/" if is_dir else ""
            lines.append(f"{prefix}{branch}{entry.name}{suffix}")
            if is_dir and (max_depth is None or depth < max_depth):
                walk(Path(entry.path), prefix + ("    " if last else "│   "), depth + 1)

    walk(root_path, "", 1)
    return lines


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Print a directory as a tree.")
    p.add_argument("path", nargs="?", default=".", help="Directory to print (default: current folder)")
    p.add_argument("--max-depth", type=int, default=None, help="Limit how deep to go")
    p.add_argument("--hidden", action="store_true", help="Include dotfiles and hidden folders")
    args = p.parse_args(argv)
    try:
        print("\n".join(tree_lines(args.path, max_depth=args.max_depth, include_hidden=args.hidden)))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
