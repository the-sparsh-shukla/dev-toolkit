#!/usr/bin/env python3
"""Turn headings and titles into URL-friendly slugs."""
from __future__ import annotations
import argparse, re, unicodedata

def slugify(text: str, separator: str = "-", max_length: int = 0) -> str:
    if not separator or len(separator) != 1 or separator.isalnum(): raise ValueError("separator must be a single non-alphanumeric character")
    if max_length is not None and max_length < 0: raise ValueError("max_length must not be negative")
    normalized = unicodedata.normalize("NFKD", str(text or ""))
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", separator, ascii_text).strip(separator)
    slug = re.sub(re.escape(separator) + "{2,}", separator, slug)
    if max_length and len(slug) > max_length:
        slug = slug[:max_length].rstrip(separator)
    return slug

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Convert text to a URL-friendly slug.")
    p.add_argument("text", help="Text to slugify, for example a blog post title")
    p.add_argument("--separator", default="-", help="Separator between words, default: -")
    p.add_argument("--max-length", type=int, default=0, help="Maximum slug length; 0 means no limit")
    a = p.parse_args(argv)
    try: print(slugify(a.text, separator=a.separator, max_length=a.max_length))
    except ValueError as e: print(f"error: {e}"); return 2
    return 0

if __name__ == "__main__": raise SystemExit(main())
