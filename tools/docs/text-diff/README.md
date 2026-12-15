# Text Diff

Compare two text files with a unified diff and a short added/removed/unchanged summary. Exits with code 1 when the files differ, so it drops neatly into scripts.

```bash
python3 tools/docs/text-diff/text_diff.py draft_v1.txt draft_v2.txt
python3 tools/docs/text-diff/text_diff.py a.txt b.txt --stats-only
```
