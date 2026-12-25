#!/usr/bin/env python3
"""Convert between Unix timestamps and ISO 8601 dates."""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timedelta, timezone


def _fixed_tz(offset_minutes: int) -> timezone:
    if not -12 * 60 <= offset_minutes <= 14 * 60:
        raise ValueError("offset must be between -12:00 and +14:00 (in minutes)")
    return timezone(timedelta(minutes=offset_minutes))


def epoch_to_iso(timestamp: float, offset_minutes: int = 0) -> str:
    """Format a Unix timestamp as an ISO 8601 string at a fixed UTC offset."""
    try:
        value = float(timestamp)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid timestamp: {timestamp!r}") from exc
    try:
        moment = datetime.fromtimestamp(value, tz=_fixed_tz(offset_minutes))
    except (OverflowError, OSError, ValueError) as exc:
        raise ValueError(f"timestamp out of range: {timestamp!r}") from exc
    return moment.isoformat()


def iso_to_epoch(text: str, offset_minutes: int = 0) -> float:
    """Parse an ISO 8601 date/time into a Unix timestamp.

    A trailing ``Z`` means UTC. Times without an offset are read in the
    fixed offset given by ``offset_minutes`` (UTC by default).
    """
    raw = str(text or "").strip()
    if not raw:
        raise ValueError("empty date/time")
    normalized = raw[:-1] + "+00:00" if raw.endswith(("Z", "z")) else raw
    try:
        moment = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise ValueError(f"invalid ISO 8601 date/time: {text!r}") from exc
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=_fixed_tz(offset_minutes))
    value = moment.timestamp()
    return int(value) if float(value).is_integer() else value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert between Unix timestamps and ISO 8601 dates.")
    parser.add_argument("value", help="A Unix timestamp, or an ISO 8601 date/time with --to-epoch")
    parser.add_argument("--to-epoch", action="store_true", help="Treat VALUE as ISO 8601 and print the Unix timestamp")
    parser.add_argument("--offset-minutes", type=int, default=0, help="Fixed UTC offset in minutes for ISO output / naive input (default: 0)")
    args = parser.parse_args(argv)
    try:
        result = iso_to_epoch(args.value, args.offset_minutes) if args.to_epoch else epoch_to_iso(float(args.value), args.offset_minutes)
    except ValueError as exc:
        # float() on a bad timestamp lands here too, with a plainer message.
        message = str(exc)
        if not args.to_epoch and "could not convert" in message or "invalid literal" in message:
            message = f"invalid timestamp: {args.value!r}"
        print(f"error: {message}", file=sys.stderr)
        return 2
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
