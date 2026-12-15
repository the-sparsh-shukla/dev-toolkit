# JSON to CSV

Convert a JSON array of objects — or a single JSON object — into CSV. Columns are the union of all object keys, in the order they first appear, and missing keys become blank cells. Nested objects and arrays are kept readable by writing them as compact JSON in the cell, `null` becomes an empty cell, and booleans are written as `true`/`false`.

```bash
python3 tools/data/json-to-csv/json_to_csv.py people.json
cat people.json | python3 tools/data/json-to-csv/json_to_csv.py --delimiter ';' > people.csv
```

Reads from a file or stdin, and can write to a file with `--output`.
