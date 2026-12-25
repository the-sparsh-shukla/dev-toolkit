#!/usr/bin/env python3
"""Percent-encode/decode text and build or parse URL query strings."""
from __future__ import annotations

import argparse
import json
import re
import sys
from urllib.parse import parse_qsl, quote, unquote, urlencode

_BAD_ESCAPE = re.compile(r"%(?![0-9A-Fa-f]{2})")


def encode_component(text: str, safe: str = "") -> str:
    """Percent-encode one URL component (a path segment, a query value, ...)."""
    return quote(str(text), safe=safe, encoding="utf-8", errors="strict")


def decode_component(text: str, *, plus_as_space: bool = False) -> str:
    """Decode a percent-encoded component, rejecting malformed escapes.

    ``+`` stays a literal plus unless ``plus_as_space`` is set, which is
    the right reading inside query strings but not inside path segments.
    """
    raw = str(text)
    bad = _BAD_ESCAPE.search(raw)
    if bad:
        raise ValueError(f"invalid percent escape at position {bad.start()}: {raw[bad.start():bad.start() + 3]!r}")
    try:
        if plus_as_space:
            return unquote(raw.replace("+", " "), encoding="utf-8", errors="strict")
        return unquote(raw, encoding="utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ValueError(f"percent-decoded bytes are not valid UTF-8: {exc}") from exc


def parse_query(query: str) -> dict:
    """Parse a query string into ``{key: [values...]}``, keeping repeated keys and blank values."""
    raw = str(query or "").strip()
    if raw.startswith("?"):
        raw = raw[1:]
    parsed: dict[str, list[str]] = {}
    for key, value in parse_qsl(raw, keep_blank_values=True):
        parsed.setdefault(key, []).append(value)
    return parsed


def build_query(params) -> str:
    """Build a query string from a mapping or a list of ``(key, value)`` pairs.

    List values expand into repeated keys, spaces become ``+``.
    """
    if isinstance(params, dict):
        items = [(key, value) for key, value in params.items()]
    else:
        items = [(key, value) for key, value in params]
    flattened = []
    for key, value in items:
        if isinstance(value, (list, tuple)):
            flattened.extend((key, item) for item in value)
        elif value is None:
            flattened.append((key, ""))
        else:
            flattened.append((key, value))
    return urlencode(flattened, doseq=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Percent-encode/decode text and work with URL query strings.")
    parser.add_argument("action", choices=["encode", "decode", "parse", "build"], help="What to do")
    parser.add_argument("input", nargs="?", help="Input text (default: stdin); for build, a JSON object")
    parser.add_argument("--safe", default="", help="Characters to leave unescaped when encoding (default: none)")
    parser.add_argument("--plus", action="store_true", help="When decoding, read + as a space (query-string style)")
    args = parser.parse_args(argv)
    text = args.input if args.input is not None else sys.stdin.read()
    try:
        if args.action == "encode":
            result = encode_component(text, safe=args.safe)
        elif args.action == "decode":
            result = decode_component(text.strip(), plus_as_space=args.plus)
        elif args.action == "parse":
            result = json.dumps(parse_query(text), indent=2)
        else:
            try:
                params = json.loads(text)
            except ValueError as exc:
                raise ValueError(f"build expects a JSON object or array of pairs: {exc}") from exc
            if not isinstance(params, (dict, list)):
                raise ValueError("build expects a JSON object or array of pairs")
            result = build_query(params)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
