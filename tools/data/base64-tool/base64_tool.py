#!/usr/bin/env python3
"""Encode or decode Base64 text, with URL-safe variants."""
from __future__ import annotations
import argparse
import base64
import binascii
import sys
from pathlib import Path


def encode_text(text: str, *, urlsafe: bool = False) -> str:
    raw = text.encode("utf-8")
    encoded = base64.urlsafe_b64encode(raw) if urlsafe else base64.b64encode(raw)
    return encoded.decode("ascii")


def decode_text(data: str, *, urlsafe: bool = False) -> str:
    cleaned = "".join(data.split())
    try:
        if urlsafe:
            raw = base64.urlsafe_b64decode(cleaned.encode("ascii"))
        else:
            raw = base64.b64decode(cleaned.encode("ascii"), validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError(f"invalid Base64 input: {exc}") from exc
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("decoded bytes are not valid UTF-8 text") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Encode or decode Base64.")
    parser.add_argument("action", choices=["encode", "decode"], help="What to do")
    parser.add_argument("input", nargs="?", help="Text to process (default: stdin, or --file)")
    parser.add_argument("--file", help="Read input from this file instead")
    parser.add_argument("--urlsafe", action="store_true", help="Use the URL-safe alphabet")
    parser.add_argument("-o", "--output", help="Write result to this file instead of stdout")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8") if args.file else (args.input if args.input is not None else sys.stdin.read())
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    try:
        result = encode_text(text, urlsafe=args.urlsafe) if args.action == "encode" else decode_text(text, urlsafe=args.urlsafe)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.output:
        Path(args.output).write_text(result + "\n", encoding="utf-8")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
