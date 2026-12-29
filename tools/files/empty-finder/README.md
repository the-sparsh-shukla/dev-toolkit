# Empty Finder

Find zero-byte files and completely empty folders in a directory tree, printed relative to where you started scanning. A folder that holds only a dotfile still counts as having something in it, so it is not reported.

```bash
python3 tools/files/empty-finder/empty_finder.py downloads/
python3 tools/files/empty-finder/empty_finder.py . --dirs-only
```
