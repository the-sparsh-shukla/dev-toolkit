#!/usr/bin/env python3
"""Parse and format durations: '1h30m', '01:30:00' and plain seconds.

Accepted input is a bare number of seconds, a colon time (HH:MM:SS or
MM:SS), or number+unit pieces in any order (w, d, h, m, s), e.g. '1h30m15s'.
"""
from __future__ import annotations

import argparse
import re
import sys

UNIT_SECONDS = {"w": 7 * 24 * 3600, "d": 24 * 3600, "h": 3600, "m": 60, "s": 1}
_PART_RE = re.compile(r"(\d+(?:\.\d+)?)\s*([wdhms])", re.IGNORECASE)


def _tidy(value):
    return int(value) if float(value).is_integer() else float(value)


def parse_duration(text) -> float:
    """Parse a duration string into seconds (int when it lands on a whole second)."""
    if isinstance(text, (int, float)):
        if text < 0:
            raise ValueError("duration cannot be negative")
        return _tidy(text)
    raw = str(text or "").strip()
    if not raw:
        raise ValueError("empty duration")
    if ":" in raw:
        parts = raw.split(":")
        if len(parts) not in (2, 3) or any(not p.isdigit() for p in parts):
            raise ValueError(f"not a colon duration: {text!r}")
        nums = [int(p) for p in parts]
        if len(nums) == 2:
            minutes, seconds = nums
            if seconds >= 60:
                raise ValueError("seconds part must be under 60 in MM:SS")
            return minutes * 60 + seconds
        hours, minutes, seconds = nums
        if minutes >= 60 or seconds >= 60:
            raise ValueError("minutes and seconds parts must be under 60 in HH:MM:SS")
        return hours * 3600 + minutes * 60 + seconds
    try:
        return _tidy(float(raw))
    except ValueError:
        pass
    total, pos = 0.0, 0
    text_lower = raw.lower().replace(" ", "")
    for match in _PART_RE.finditer(text_lower):
        if match.start() != pos:
            raise ValueError(f"not a duration: {text!r}")
        total += float(match.group(1)) * UNIT_SECONDS[match.group(2)]
        pos = match.end()
    if pos != len(text_lower) or pos == 0:
        raise ValueError(f"not a duration: {text!r}")
    return _tidy(total)


def format_duration(seconds) -> str:
    """Format seconds as compact pieces, largest unit first: '1d 1h 1m 1s'."""
    if seconds < 0:
        raise ValueError("duration cannot be negative")
    remaining = int(round(float(seconds)))
    if remaining == 0:
        return "0s"
    pieces = []
    for suffix, size in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
        value, remaining = divmod(remaining, size)
        if value:
            pieces.append(f"{value}{suffix}")
    return " ".join(pieces)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Parse a duration to seconds, or format seconds as a duration.")
    p.add_argument("value", help="Duration like '1h30m' / '01:30:00', or seconds with --format")
    p.add_argument("--format", action="store_true", help="Treat VALUE as seconds and print the formatted duration")
    args = p.parse_args(argv)
    try:
        print(format_duration(parse_duration(args.value)) if args.format else parse_duration(args.value))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
