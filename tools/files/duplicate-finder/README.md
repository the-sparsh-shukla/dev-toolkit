# Duplicate Finder

Scan a folder recursively and find files with identical content. It groups by file size first (fast), then only hashes files that share a size, so large trees stay quick. For each duplicate set it prints the SHA-256 hash, the size, and how many bytes the extra copies waste — but it never deletes anything; deciding what to keep is yours.

```bash
python3 tools/files/duplicate-finder/duplicate_finder.py ~/Pictures
python3 tools/files/duplicate-finder/duplicate_finder.py ~/Downloads --min-size 10240
```

Use `--min-size` to ignore tiny files (logs, empty placeholders) that are not worth chasing.
