#!/usr/bin/env python3
"""Summarize an Apache/Nginx common-format access log."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

_LOG_RE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<request>[^"]*)" (?P<status>\d{3}) (?P<bytes>\S+)'
)


def parse_line(line: str) -> dict | None:
    """Parse one common-log-format line, or return None if it does not match."""
    match = _LOG_RE.match(str(line or "").strip())
    if not match:
        return None
    bytes_field = match.group("bytes")
    if bytes_field == "-":
        sent = 0
    elif bytes_field.isdigit():
        sent = int(bytes_field)
    else:
        return None
    parts = match.group("request").split()
    method = parts[0] if parts else "-"
    path = parts[1] if len(parts) >= 2 else "-"
    return {
        "ip": match.group("ip"),
        "timestamp": match.group("time"),
        "method": method,
        "path": path,
        "status": int(match.group("status")),
        "bytes": sent,
    }


def _top(counter: Counter, key_name: str, top: int) -> list[dict]:
    ordered = sorted(counter.items(), key=lambda item: (-item[1], item[0]))
    return [{key_name: name, "count": count} for name, count in ordered[:top]]


def summarize(text: str, top: int = 5) -> dict:
    """Summarize access-log *text*.

    Lines that do not match the common log format are counted as
    unparsed instead of failing the whole summary. Blank lines are ignored.
    """
    if top < 1:
        raise ValueError("top must be at least 1")
    lines = [line for line in str(text or "").splitlines() if line.strip()]
    paths: Counter = Counter()
    ips: Counter = Counter()
    methods: Counter = Counter()
    classes: Counter = Counter()
    parsed = 0
    total_bytes = 0
    for line in lines:
        entry = parse_line(line)
        if entry is None:
            continue
        parsed += 1
        paths[entry["path"]] += 1
        ips[entry["ip"]] += 1
        methods[entry["method"]] += 1
        classes[f"{entry['status'] // 100}xx"] += 1
        total_bytes += entry["bytes"]
    return {
        "lines": len(lines),
        "parsed": parsed,
        "unparsed": len(lines) - parsed,
        "total_bytes": total_bytes,
        "status_classes": {name: classes[name] for name in sorted(classes)},
        "methods": {name: methods[name] for name in sorted(methods)},
        "top_paths": _top(paths, "path", top),
        "top_ips": _top(ips, "ip", top),
    }


def format_summary(summary: dict) -> str:
    lines = [
        f"Lines: {summary['lines']}",
        f"Parsed: {summary['parsed']}",
        f"Unparsed: {summary['unparsed']}",
        f"Bytes sent: {summary['total_bytes']}",
        "Status classes: " + (", ".join(f"{name}={count}" for name, count in summary["status_classes"].items()) or "-"),
        "Methods: " + (", ".join(f"{name}={count}" for name, count in summary["methods"].items()) or "-"),
        "Top paths:",
    ]
    lines.extend(f"  {entry['count']:>6}  {entry['path']}" for entry in summary["top_paths"])
    lines.append("Top IPs:")
    lines.extend(f"  {entry['count']:>6}  {entry['ip']}" for entry in summary["top_ips"])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize an Apache/Nginx common-format access log.")
    parser.add_argument("file", nargs="?", help="Log file to read (default: stdin)")
    parser.add_argument("--top", type=int, default=5, help="How many top paths/IPs to show (default: 5)")
    parser.add_argument("--json", action="store_true", help="Print the summary as JSON")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8", errors="replace") if args.file else sys.stdin.read()
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    try:
        summary = summarize(text, top=args.top)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(summary, indent=2) if args.json else format_summary(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
