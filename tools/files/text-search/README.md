# Text Search

Find every line containing a piece of text anywhere under a folder, with optional case-insensitive matching and an extension filter. Binary files are skipped safely and only matching lines are printed.

```bash
python3 tools/files/text-search/text_search.py "TODO" . --ext md,py
python3 tools/files/text-search/text_search.py "hello" notes.txt --ignore-case
```
