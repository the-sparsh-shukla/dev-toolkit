#!/usr/bin/env python3
"""Convert numbers between bases 2 and 36."""
from __future__ import annotations
import argparse, sys

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def _check_base(base: int) -> int:
    if not isinstance(base, int) or isinstance(base, bool) or not 2 <= base <= 36: raise ValueError("base must be an integer between 2 and 36")
    return base

def convert_base(value: str, from_base: int = 10, to_base: int = 10) -> str:
    _check_base(from_base); _check_base(to_base)
    text = str(value).strip().replace("_", "").replace(" ", "")
    if not text: raise ValueError("value must not be empty")
    sign = ""
    if text[0] in "+-":
        if text[0] == "-": sign = "-"
        text = text[1:]
    if not text: raise ValueError("value must not be empty")
    try: number = int(text, from_base)
    except ValueError: raise ValueError(f"{value!r} is not a valid base-{from_base} number") from None
    if number == 0: return "0"
    out = []
    while number:
        number, rem = divmod(number, to_base); out.append(DIGITS[rem])
    return sign + "".join(reversed(out))

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Convert a number between bases 2 and 36.")
    parser.add_argument("value", help="Number to convert, for example 255 or FF")
    parser.add_argument("--from-base", type=int, default=10, help="Base of the input value (default: 10)")
    parser.add_argument("--to-base", type=int, default=10, help="Base to convert to (default: 10)")
    args = parser.parse_args(argv)
    try: print(convert_base(args.value, args.from_base, args.to_base))
    except ValueError as exc: print(f"error: {exc}", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
