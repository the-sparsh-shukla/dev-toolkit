#!/usr/bin/env python3
"""Count words, sentences, paragraphs, and reading time in a text file."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

WORDS_PER_MINUTE = 200


def analyze_text(text: str) -> dict:
    """Return basic counts for *text*."""
    words = re.findall(r"\S+", text)
    sentences = re.findall(r"[.!?]+(?=\s|$)", text)
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()] if text.strip() else []
    return {
        "words": len(words),
        "characters": len(text),
        "characters_no_spaces": len(re.sub(r"\s", "", text)),
        "lines": text.count("\n") + (1 if text and not text.endswith("\n") else 0) if text else 0,
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "reading_minutes": round(len(words) / WORDS_PER_MINUTE, 1),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count words and reading time in a text file.")
    parser.add_argument("file", nargs="?", help="Text file to read (default: stdin)")
    parser.add_argument("--json", action="store_true", help="Print counts as JSON")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    stats = analyze_text(text)
    if args.json:
        print(json.dumps(stats, indent=2))
    else:
        for key in ["words", "sentences", "paragraphs", "lines", "characters", "characters_no_spaces", "reading_minutes"]:
            label = key.replace("_", " ").capitalize()
            value = f"{stats[key]} min" if key == "reading_minutes" else stats[key]
            print(f"{label}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
