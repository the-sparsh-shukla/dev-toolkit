#!/usr/bin/env python3
"""Caesar cipher: shift letters by a fixed amount, keeping case.

Good for learning how substitution ciphers work and for little
puzzle-style notes. It is not encryption anyone should rely on --
there are only 25 possible shifts, and --brute tries them all.
"""
from __future__ import annotations

import argparse
import string
import sys


def caesar(text: str, shift: int, decode: bool = False) -> str:
    """Shift every letter by `shift`; decoding shifts the other way."""
    amount = (-int(shift) if decode else int(shift)) % 26
    out = []
    for ch in str(text or ""):
        if "a" <= ch <= "z":
            out.append(chr((ord(ch) - 97 + amount) % 26 + 97))
        elif "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + amount) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)


def brute_force(text: str):
    """Return [(shift, decoded), ...] for every shift 1..25."""
    return [(shift, caesar(text, shift, decode=True)) for shift in range(1, 26)]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Caesar-shift text (letters only, case preserved).")
    p.add_argument("text", nargs="?", help="Text to shift (reads stdin when omitted)")
    p.add_argument("--shift", type=int, default=3, help="Shift amount (default: 3)")
    p.add_argument("--decode", action="store_true", help="Shift backwards instead of forwards")
    p.add_argument("--brute", action="store_true", help="Try all 25 shifts and print each result")
    args = p.parse_args(argv)
    text = args.text if args.text is not None else sys.stdin.read().rstrip("\n")
    if args.brute:
        for shift, decoded in brute_force(text):
            print(f"shift {shift:>2}: {decoded}")
    else:
        print(caesar(text, args.shift, decode=args.decode))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
