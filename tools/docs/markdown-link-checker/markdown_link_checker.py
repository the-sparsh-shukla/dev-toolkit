#!/usr/bin/env python3
"""Check that Markdown links to local files actually point at files that exist."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

LINK_RE = re.compile(r"!?\[([^\]]*)\]\(([^)]+)\)")


def extract_links(markdown_text: str) -> list[tuple[str, str]]:
    """Return (link text, target) pairs for Markdown links and images."""
    links = []
    for text, target in LINK_RE.findall(markdown_text):
        links.append((text, target.strip().strip("<>")))
    return links


def is_local_target(target: str) -> bool:
    if not target or target.startswith("#"):
        return False
    parsed = urlparse(target)
    if parsed.scheme in ("http", "https", "mailto", "ftp", "tel"):
        return False
    if target.startswith("//"):
        return False
    return True


def local_path_for(base_dir: Path, target: str) -> Path:
    path_part = unquote(urlparse(target).path)
    return (base_dir / path_part)


def find_broken_links(markdown_path: Path) -> list[str]:
    """Return local link targets in *markdown_path* whose files do not exist."""
    markdown_path = Path(markdown_path)
    text = markdown_path.read_text(encoding="utf-8")
    broken = []
    for _label, target in extract_links(text):
        if not is_local_target(target):
            continue
        if not local_path_for(markdown_path.parent, target).exists():
            broken.append(target)
    return broken


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check local links in a Markdown file.")
    parser.add_argument("file", help="Markdown file to check")
    args = parser.parse_args(argv)
    target_file = Path(args.file)
    if not target_file.is_file():
        print(f"error: cannot read {target_file}", file=sys.stderr)
        return 2
    broken = find_broken_links(target_file)
    if broken:
        print("Broken local links:")
        for target in broken:
            print(f"  {target}")
        return 1
    print("OK - all local links resolve")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
