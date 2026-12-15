#!/usr/bin/env python3
"""Compute file hashes (MD5, SHA-1, SHA-256, ...) and verify files against expected hashes."""
from __future__ import annotations
import argparse
import hashlib
import hmac
import sys
from pathlib import Path

SUPPORTED = sorted(hashlib.algorithms_guaranteed)


def _new_hasher(algorithm: str):
    name = algorithm.lower().replace("-", "").replace("_", "")
    normalized = {"sha256": "sha256", "sha1": "sha1", "md5": "md5", "sha512": "sha512", "sha224": "sha224", "sha384": "sha384", "blake2b": "blake2b", "blake2s": "blake2s", "sha3224": "sha3_224", "sha3256": "sha3_256", "sha3384": "sha3_384", "sha3512": "sha3_512"}
    key = name.replace("sha3", "sha3")
    if key not in normalized:
        raise ValueError(f"unsupported algorithm: {algorithm} (choose from: {', '.join([a for a in SUPPORTED if not a.startswith('shake')])})")
    return hashlib.new(normalized[key])


def hash_bytes(data: bytes, algorithm: str = "sha256") -> str:
    hasher = _new_hasher(algorithm)
    hasher.update(data)
    return hasher.hexdigest()


def hash_file(path: Path, algorithm: str = "sha256", *, chunk_size: int = 8192) -> str:
    hasher = _new_hasher(algorithm)
    with Path(path).open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def verify_file(path: Path, expected: str, algorithm: str = "sha256") -> bool:
    actual = hash_file(path, algorithm)
    return hmac.compare_digest(actual.lower(), expected.strip().lower())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Hash files or verify a file against an expected hash.")
    parser.add_argument("files", nargs="+", help="Files to hash")
    parser.add_argument("--algorithm", default="sha256", help="Hash algorithm (default: sha256)")
    parser.add_argument("--check", metavar="EXPECTED", help="Expected hash; with one file, verify it and exit 0 only on a match")
    args = parser.parse_args(argv)
    try:
        _new_hasher(args.algorithm)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.check:
        if len(args.files) != 1:
            print("error: --check needs exactly one file", file=sys.stderr)
            return 2
        target = Path(args.files[0])
        if not target.is_file():
            print(f"error: cannot read {target}", file=sys.stderr)
            return 2
        ok = verify_file(target, args.check, args.algorithm)
        print("OK - hash matches" if ok else "MISMATCH - hash differs")
        return 0 if ok else 1
    status = 0
    for name in args.files:
        target = Path(name)
        if not target.is_file():
            print(f"error: cannot read {target}", file=sys.stderr)
            status = 2
            continue
        print(f"{hash_file(target, args.algorithm)}  {target}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
