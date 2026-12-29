#!/usr/bin/env python3
"""Count word frequencies in text, most frequent first.

Words are matched case-insensitively, punctuation is dropped, and ties
are ordered alphabetically so the output is stable between runs.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter

_WORD_RE = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")


def word_frequencies(text: str, min_length: int = 1) -> Counter:
    """Count words of at least min_length characters in text."""
    if min_length < 1:
        raise ValueError("min_length must be at least 1")
    words = [w for w in _WORD_RE.findall(str(text or "").lower()) if len(w) >= min_length]
    return Counter(words)


def top_words(text: str, n: int = 10, min_length: int = 1):
    """Return the n most common words as (word, count) pairs, ties alphabetical."""
    if n < 1:
        raise ValueError("n must be at least 1")
    ranked = sorted(word_frequencies(text, min_length).items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:n]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Count the most frequent words in a text file.")
    p.add_argument("path", nargs="?", default="-", help="Text file to read, or - for stdin (default)")
    p.add_argument("--top", type=int, default=10, help="How many words to show (default: 10)")
    p.add_argument("--min-length", type=int, default=1, help="Ignore words shorter than this (default: 1)")
    p.add_argument("--json", action="store_true", help="Print the top words as a JSON object")
    args = p.parse_args(argv)
    try:
        text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
        ranked = top_words(text, n=args.top, min_length=args.min_length)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(dict(ranked), indent=2))
    else:
        for word, count in ranked:
            print(f"{count:>6}  {word}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
