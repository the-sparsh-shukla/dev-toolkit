#!/usr/bin/env python3
"""Generate random version 4 or time-based version 1 UUIDs."""
from __future__ import annotations
import argparse, sys, uuid

def generate_uuid(version: int = 4) -> str:
    if version == 4: return str(uuid.uuid4())
    if version == 1: return str(uuid.uuid1())
    raise ValueError("version must be 1 or 4")

def generate_uuids(count: int = 1, version: int = 4) -> list[str]:
    if not isinstance(count, int) or isinstance(count, bool) or count < 1: raise ValueError("count must be a positive integer")
    return [generate_uuid(version) for _ in range(count)]

def is_valid_uuid(value: str) -> bool:
    try: uuid.UUID(str(value)); return True
    except (ValueError, AttributeError, TypeError): return False

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Generate UUIDs using the standard library uuid module.")
    p.add_argument("--count", type=int, default=1, help="How many UUIDs to generate (default: 1)")
    p.add_argument("--version", type=int, choices=[1, 4], default=4, help="UUID version: 4 random (default) or 1 time-based")
    a = p.parse_args(argv)
    try: values = generate_uuids(a.count, a.version)
    except ValueError as e: print(f"error: {e}", file=sys.stderr); return 2
    for v in values: print(v)
    return 0

if __name__ == "__main__": raise SystemExit(main())
