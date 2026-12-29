#!/usr/bin/env python3
"""Create and verify a SHA-256 manifest for a directory tree.

Manifest lines look like sha256sum output: '<hash>  <relative path>'.
Verifying reports ok / changed / missing per entry and exits non-zero
if anything changed or disappeared, which makes it handy in scripts.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from pathlib import Path


def file_sha256(path, chunk_size: int = 65536) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_manifest(root, exclude=()):
    """Return manifest text ('<hash>  <relpath>' lines, sorted by path)."""
    root_path = Path(root)
    if not root_path.is_dir():
        raise ValueError(f"not a directory: {root}")
    skip = {str(Path(e)) for e in exclude}
    lines = []
    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames.sort()
        for name in sorted(filenames):
            path = Path(dirpath) / name
            rel = path.relative_to(root_path).as_posix()
            if rel in skip:
                continue
            lines.append((rel, f"{file_sha256(path)}  {rel}"))
    lines.sort(key=lambda item: item[0])
    return "".join(line + "\n" for _, line in lines)


def parse_manifest(text: str):
    """Parse manifest text into {relpath: hash}; keeps file order."""
    entries = {}
    for line in str(text or "").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) < 8:
            raise ValueError(f"bad manifest line: {line!r}")
        entries[parts[1].strip().lstrip("*")] = parts[0].lower()
    return entries


def verify_manifest(root, manifest_text: str):
    """Check a tree against a manifest. Returns ok/changed/missing relpath lists."""
    root_path = Path(root)
    ok, changed, missing = [], [], []
    for rel, expected in parse_manifest(manifest_text).items():
        path = root_path / rel
        if not path.is_file():
            missing.append(rel)
        elif file_sha256(path) == expected:
            ok.append(rel)
        else:
            changed.append(rel)
    return {"ok": ok, "changed": changed, "missing": missing}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Create or verify a SHA-256 manifest for a folder.")
    p.add_argument("mode", choices=["create", "verify"], help="create a manifest, or verify against one")
    p.add_argument("path", help="Directory to hash / check")
    p.add_argument("manifest", nargs="?", help="Manifest file (verify mode; create prints to stdout -o file)")
    p.add_argument("-o", "--output", help="Where to write the manifest (create mode)")
    args = p.parse_args(argv)
    try:
        if args.mode == "create":
            exclude = [args.output] if args.output else []
            text = build_manifest(args.path, exclude=exclude)
            if args.output:
                Path(args.output).write_text(text, encoding="utf-8")
            else:
                sys.stdout.write(text)
            return 0
        if not args.manifest:
            p.error("verify mode needs a manifest file")
        result = verify_manifest(args.path, Path(args.manifest).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    for rel in result["ok"]:
        print(f"OK      {rel}")
    for rel in result["changed"]:
        print(f"CHANGED {rel}")
    for rel in result["missing"]:
        print(f"MISSING {rel}")
    problems = len(result["changed"]) + len(result["missing"])
    print(f"{len(result['ok'])} ok, {len(result['changed'])} changed, {len(result['missing'])} missing")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
