# Checksum Manifest

Build a SHA-256 manifest for a folder (`<hash>  <relative path>` per line, similar to `sha256sum` output) and later verify the folder against it. Verification sorts entries into ok, changed and missing, and exits non-zero when anything changed or vanished, so it drops neatly into a script.

```bash
python3 tools/files/checksum-manifest/checksum_manifest.py create downloads/ -o downloads.sha256
python3 tools/files/checksum-manifest/checksum_manifest.py verify downloads/ downloads.sha256
```
