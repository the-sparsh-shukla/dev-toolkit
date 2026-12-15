#!/usr/bin/env python3
"""Convert an HTML file or HTTP page saved locally to plain text."""
from __future__ import annotations
import argparse, html, re, sys
from html.parser import HTMLParser
from pathlib import Path

BLOCK_TAGS = {"p","div","section","article","header","footer","li","ul","ol","tr","h1","h2","h3","h4","h5","h6","br","hr","blockquote","pre","table"}
SKIP_TAGS = {"script", "style", "noscript"}

class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.parts=[]; self.skip=0
    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS: self.skip += 1
        elif tag in BLOCK_TAGS: self.parts.append(chr(10))
    def handle_endtag(self, tag):
        if tag in SKIP_TAGS and self.skip: self.skip -= 1
        elif tag in BLOCK_TAGS: self.parts.append(chr(10))
    def handle_data(self, data):
        if not self.skip: self.parts.append(data)

def html_to_text(source: str) -> str:
    parser = _TextExtractor(); parser.feed(source or "")
    text = html.unescape("".join(parser.parts))
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in text.splitlines()]
    return chr(10).join(ln for ln in lines if ln)

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Strip HTML tags and print readable plain text.")
    p.add_argument("file", nargs="?", help="HTML file to convert; reads stdin when omitted")
    a = p.parse_args(argv)
    try: source = Path(a.file).read_text(encoding="utf-8", errors="ignore") if a.file else sys.stdin.read()
    except OSError as e: print(f"error: {e}", file=sys.stderr); return 2
    out = html_to_text(source)
    if out: print(out)
    return 0

if __name__ == "__main__": raise SystemExit(main())
