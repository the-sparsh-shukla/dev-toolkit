#!/usr/bin/env python3
"""List the contents of a zip or tar archive without extracting it.

Supports .zip, .tar, .tar.gz/.tgz and .tar.bz2/.tar.xz (any tar the
stdlib can open). Folder entries are marked with a trailing slash.
"""
from __future__ import annotations

import argparse
import sys
import tarfile
import zipfile
from pathlib import Path

TAR_SUFFIXES = (".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tbz2", ".tar.xz", ".txz")


def _entry(name: str, size: int, is_dir: bool):
    return {"name": name.rstrip("/") + ("/" if is_dir else ""), "size": int(size), "is_dir": bool(is_dir)}


def list_archive(path):
    """Return [{'name', 'size', 'is_dir'}, ...] for a zip/tar archive, in archive order."""
    path_str = str(path)
    lower = path_str.lower()
    if lower.endswith(".zip"):
        with zipfile.ZipFile(path) as zf:
            return [_entry(info.filename, info.file_size, info.is_dir()) for info in zf.infolist()]
    if lower.endswith(TAR_SUFFIXES):
        with tarfile.open(path) as tf:
            return [_entry(m.name, m.size, m.isdir()) for m in tf.getmembers()]
    raise ValueError(f"unsupported archive type (want .zip or .tar*): {path}")


def format_listing(entries) -> str:
    lines = [f"{e['size']:>12}  {e['name']}" for e in entries]
    lines.append(f"{len(entries)} entries, {sum(e['size'] for e in entries)} bytes uncompressed")
    return "\n".join(lines)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="List a zip/tar archive without extracting it.")
    p.add_argument("path", help="Archive file (.zip, .tar, .tar.gz, ...)")
    args = p.parse_args(argv)
    try:
        print(format_listing(list_archive(args.path)))
    except (OSError, ValueError, tarfile.TarError, zipfile.BadZipFile) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
