# Hash Checker

Compute a file's hash (MD5, SHA-1, SHA-256, SHA-512, SHA-3, BLAKE2, and the other algorithms Python guarantees) without loading the whole file into memory, or verify a downloaded file against an expected hash:

```bash
python3 tools/security/hash-checker/hash_checker.py ubuntu.iso
python3 tools/security/hash-checker/hash_checker.py ubuntu.iso --check 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08
python3 tools/security/hash-checker/hash_checker.py photo.jpg notes.txt --algorithm sha512
```

`--check` prints `OK`/`MISMATCH` and exits non-zero on a mismatch, so it works in scripts. Hash comparisons are case-insensitive and timing-safe.
