#!/usr/bin/env python3
"""Convert between integers (1-3999) and Roman numerals.

from_roman only accepts canonical spellings, so 'IIII', 'IC' and 'VX'
are rejected rather than quietly read as numbers.
"""
from __future__ import annotations

import argparse
import re
import sys

_VALUES = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]
_CANONICAL = re.compile(r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")


def to_roman(number) -> str:
    """Convert an int in 1..3999 to its Roman numeral."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise ValueError("to_roman needs an integer")
    if not 1 <= number <= 3999:
        raise ValueError("Roman numerals here cover 1 to 3999")
    out = []
    for value, symbol in _VALUES:
        while number >= value:
            out.append(symbol)
            number -= value
    return "".join(out)


def from_roman(text) -> int:
    """Parse a canonical Roman numeral (any case) back to an int."""
    roman = str(text or "").strip().upper()
    if not roman or not _CANONICAL.match(roman):
        raise ValueError(f"not a canonical Roman numeral: {text!r}")
    total, pos = 0, 0
    for value, symbol in _VALUES:
        while roman.startswith(symbol, pos):
            total += value
            pos += len(symbol)
    return total


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Convert between a number and a Roman numeral.")
    p.add_argument("value", help="Integer 1-3999, or a Roman numeral to turn back into a number")
    args = p.parse_args(argv)
    try:
        if args.value.strip().isdigit():
            print(to_roman(int(args.value)))
        else:
            print(from_roman(args.value))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
