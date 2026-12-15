#!/usr/bin/env python3
"""Decode a JSON Web Token without verifying its signature."""
from __future__ import annotations
import argparse, base64, json, sys

def _b64url_decode(segment: str) -> bytes:
    seg = segment.strip()
    if not seg: raise ValueError("token segments must not be empty")
    pad = "=" * (-len(seg) % 4)
    try: return base64.urlsafe_b64decode((seg + pad).encode("ascii"))
    except Exception: raise ValueError("invalid base64url segment") from None

def _decode_json_segment(segment: str, name: str):
    raw = _b64url_decode(segment)
    try: value = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError): raise ValueError(f"{name} is not valid JSON") from None
    if not isinstance(value, dict): raise ValueError(f"{name} must be a JSON object")
    return value

def decode_jwt(token: str) -> dict:
    parts = str(token).strip().split(".")
    if len(parts) != 3: raise ValueError("a JWT must have three dot-separated segments")
    return {"header": _decode_json_segment(parts[0], "header"), "payload": _decode_json_segment(parts[1], "payload"), "signature": parts[2]}

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Decode a JWT header and payload. The signature is not verified.")
    p.add_argument("token", help="JWT to decode, for example header.payload.signature")
    p.add_argument("--compact", action="store_true", help="Print compact JSON instead of indented JSON")
    a = p.parse_args(argv)
    try: result = decode_jwt(a.token)
    except ValueError as e: print(f"error: {e}", file=sys.stderr); return 2
    print(json.dumps(result, separators=(",", ":")) if a.compact else json.dumps(result, indent=2, sort_keys=True))
    return 0

if __name__ == "__main__": raise SystemExit(main())
