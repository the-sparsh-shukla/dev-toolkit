# JSON to Markdown Table

Turn a JSON array of objects into a Markdown table you can paste into a README. Columns come from the union of all keys in first-seen order (missing values stay blank), nested values print as compact JSON, and pipes or newlines inside text are escaped so the table does not break.

```bash
python3 tools/docs/json-to-markdown-table/json_to_markdown_table.py people.json
python3 tools/docs/json-to-markdown-table/json_to_markdown_table.py data.json --columns name,age
```
