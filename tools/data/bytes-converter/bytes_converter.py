#!/usr/bin/env python3
"""Format byte counts readably and parse sizes like '1.5 KiB' back to bytes.

Binary units (KiB, MiB, ...) are powers of 1024 and decimal units (KB, MB, ...)
are powers of 1000, so '1 KB' and '1 KiB' are deliberately not the same thing.
"""
from __future__ import annotations

import argparse
import re
import sys

BINARY_UNITS = [("TiB", 1024 ** 4), ("GiB", 1024 ** 3), ("MiB", 1024 ** 2), ("KiB", 1024)]
DECIMAL_UNITS = [("TB", 1000 ** 4), ("GB", 1000 ** 3), ("MB", 1000 ** 2), ("KB", 1000)]
FACTORS = {"B": 1}
FACTORS.update({name: size for name, size in BINARY_UNITS + DECIMAL_UNITS})
# common lowercase / singular spellings
for name, size in list(FACTORS.items()):
    FACTORS[name.lower()] = size
FACTORS.update({"byte": 1, "bytes": 1, "kib": 1024, "mib": 1024 ** 2, "gib": 1024 ** 3, "tib": 1024 ** 4,
                "kb": 1000, "mb": 1000 ** 2, "gb": 1000 ** 3, "tb": 1000 ** 4})

_SIZE_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*([A-Za-z]*)\s*$")


def parse_bytes(text) -> int:
    """Parse '512', '1.5 KiB' or '2MB' into a byte count (rounded to int)."""
    if isinstance(text, (int, float)):
        if text < 0:
            raise ValueError("byte count cannot be negative")
        return int(round(text))
    match = _SIZE_RE.match(str(text or ""))
    if not match:
        raise ValueError(f"not a byte size: {text!r}")
    number, unit = match.group(1), match.group(2) or "B"
    factor = FACTORS.get(unit) or FACTORS.get(unit.lower())
    if factor is None:
        raise ValueError(f"unknown unit: {unit!r}")
    return int(round(float(number) * factor))


def format_bytes(count, binary: bool = True) -> str:
    """Format a byte count with the largest unit that keeps the value >= 1."""
    if count < 0:
        raise ValueError("byte count cannot be negative")
    units = BINARY_UNITS if binary else DECIMAL_UNITS
    for name, size in units:
        if count >= size:
            value = count / size
            text = f"{value:.2f}".rstrip("0").rstrip(".")
            return f"{text} {name}"
    return f"{int(round(count))} B"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Format byte counts, or parse a size back to bytes.")
    p.add_argument("value", help="Byte count to format, e.g. 1536, or a size like '1.5KiB'")
    p.add_argument("--parse", action="store_true", help="Treat VALUE as a size (1.5KiB) and print raw bytes")
    p.add_argument("--decimal", action="store_true", help="Use decimal units (KB/MB) instead of binary (KiB/MiB)")
    args = p.parse_args(argv)
    try:
        if args.parse:
            print(parse_bytes(args.value))
        elif re.search(r"[A-Za-z]", args.value):
            print(format_bytes(parse_bytes(args.value), binary=not args.decimal))
        else:
            print(format_bytes(float(args.value), binary=not args.decimal))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
