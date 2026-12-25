# Sort Lines

A small `sort` + `uniq` in one: sort the lines of a file or stdin, optionally dropping duplicates or prefixing each line with how many times it occurred. `--numeric` sorts by the number each line starts with, `--ignore-case` folds case while sorting (and de-duplicating), and duplicates are judged by the same key the sort used.

```bash
printf 'banana\napple\nbanana\n' | python3 tools/text/sort-lines/sort_lines.py --unique
python3 tools/text/sort-lines/sort_lines.py sizes.txt --numeric --reverse
python3 tools/text/sort-lines/sort_lines.py names.txt --counts
```
