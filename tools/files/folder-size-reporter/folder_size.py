#!/usr/bin/env python3
"""Report total size, file count and largest files in a folder."""
from __future__ import annotations
import argparse, json
from pathlib import Path

def format_size(num_bytes: int) -> str:
    size = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024 or unit == "TB": return f"{size:.1f} {unit}" if unit != "B" else f"{int(size)} B"
        size /= 1024
    return f"{size:.1f} TB"

def scan_folder(path) -> dict:
    root = Path(path)
    if not root.exists(): raise ValueError(f"path does not exist: {root}")
    if root.is_file():
        return {"path": str(root), "total_bytes": root.stat().st_size, "file_count": 1, "dir_count": 0, "largest_files": [{"size": root.stat().st_size, "path": str(root)}]}
    total = 0; files = 0; dirs = 0; largest = []
    for p in root.rglob("*"):
        if p.is_dir(): dirs += 1
        elif p.is_file():
            try: s = p.stat().st_size
            except OSError: continue
            total += s; files += 1; largest.append({"size": s, "path": str(p)})
    largest.sort(key=lambda x: x["size"], reverse=True)
    return {"path": str(root), "total_bytes": total, "file_count": files, "dir_count": dirs, "largest_files": largest[:5]}

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Report the size of a folder and its largest files.")
    p.add_argument("path", nargs="?", default=".", help="Folder or file to measure (default: current folder)")
    p.add_argument("--top", type=int, default=5, help="How many largest files to list (default: 5)")
    p.add_argument("--json", action="store_true", help="Print JSON instead of plain text")
    a = p.parse_args(argv)
    try: result = scan_folder(a.path)
    except ValueError as e: print(f"error: {e}"); return 2
    result["largest_files"] = result["largest_files"][: max(0, a.top)]
    if a.json: print(json.dumps(result, indent=2))
    else:
        print(f"{result['path']}: {format_size(result['total_bytes'])} ({result['total_bytes']} bytes)")
        print(f"files: {result['file_count']}  folders: {result['dir_count']}")
        for item in result["largest_files"]: print(f"  {format_size(item['size']):>10}  {item['path']}")
    return 0

if __name__ == "__main__": raise SystemExit(main())
