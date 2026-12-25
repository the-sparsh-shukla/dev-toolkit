# Markdown Table Formatter

Turns CSV or TSV into a tidy, aligned Markdown table ready to paste into a README. The first row becomes the header (or use `--no-header` to generate `Column 1`, `Column 2`, ...), short rows are padded with empty cells, blank lines are skipped, and pipes inside values are escaped so the table does not break.

```bash
python3 tools/docs/markdown-table-formatter/markdown_table_formatter.py people.csv
printf 'a\tb\n1\t2\n' | python3 tools/docs/markdown-table-formatter/markdown_table_formatter.py --tsv
```
