#!/usr/bin/env python3
"""Generate a table of contents from Markdown headings, GitHub-style anchors included."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
LT = chr(60)
GT = chr(62)
TOC_START = LT + "!-- TOC --" + GT
TOC_END = LT + "!-- /TOC --" + GT
TOC_BLOCK_RE = re.compile(
    re.escape(TOC_START) + r"(.*?)" + re.escape(TOC_END),
    re.DOTALL | re.IGNORECASE,
)


def clean_title(raw: str) -> str:
    title = raw.strip()
    title = title.replace("`", "").replace("*", "").replace("_", "")
    return title.strip()


def slugify(title: str) -> str:
    lowered = title.lower()
    kept = "".join(c for c in lowered if c.isalnum() or c in " -_")
    return kept.replace(" ", "-")


def build_toc(markdown_text: str, *, max_depth: int = 6, indent_size: int = 2) -> str:
    headings: list[tuple[int, str]] = []
    in_fence = False
    fence_marker = ""
    for line in markdown_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            level = len(match.group(1))
            if max_depth >= level:
                headings.append((level, clean_title(match.group(2))))

    if not headings:
        return ""

    min_level = min(level for level, _ in headings)
    seen: dict[str, int] = {}
    lines: list[str] = []
    for level, title in headings:
        base_slug = slugify(title)
        count = seen.get(base_slug, 0)
        seen[base_slug] = count + 1
        slug = base_slug if count == 0 else f"{base_slug}-{count}"
        indent = " " * (indent_size * (level - min_level))
        lines.append(f"{indent}- [{title}](#{slug})")
    return "\n".join(lines)


def insert_toc(markdown_text: str, toc: str) -> str:
    """Replace the content between the TOC markers. Raises ValueError if markers are missing."""
    replacement = TOC_START + "\n" + toc + "\n" + TOC_END
    new_text, count = TOC_BLOCK_RE.subn(lambda _m: replacement, markdown_text, count=1)
    if count == 0:
        raise ValueError(f"TOC markers not found: add {TOC_START} and {TOC_END} around the TOC")
    return new_text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a Markdown table of contents.")
    parser.add_argument("file", nargs="?", help="Markdown file to read (default: stdin)")
    parser.add_argument("--max-depth", type=int, default=6, help="Deepest heading level to include (default: 6)")
    parser.add_argument("--indent", type=int, default=2, help="Spaces per nesting level (default: 2)")
    parser.add_argument(
        "--insert",
        action="store_true",
        help="Replace the TOC between TOC markers inside the file instead of printing it",
    )
    args = parser.parse_args(argv)

    if args.insert and not args.file:
        print("error: --insert needs a file", file=sys.stderr)
        return 2

    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2

    toc = build_toc(text, max_depth=args.max_depth, indent_size=args.indent)

    if args.insert:
        try:
            updated = insert_toc(text, toc)
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        Path(args.file).write_text(updated, encoding="utf-8")
        print(f"Updated TOC in {args.file}")
        return 0

    if toc:
        print(toc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
