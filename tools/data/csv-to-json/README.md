# CSV to JSON

Convert a CSV file with a header row into a JSON array of objects. By default common values are inferred — `42` becomes a number, `3.5` a float, and `true`/`false` booleans — while everything else stays a string. Use `--no-infer` to keep every cell as text.

## Usage

```bash
python3 tools/data/csv-to-json/csv_to_json.py people.csv
python3 tools/data/csv-to-json/csv_to_json.py people.csv --indent 2 -o people.json
cat people.csv | python3 tools/data/csv-to-json/csv_to_json.py
```

## Options

- `--delimiter` — CSV delimiter (default: `,`)
- `--indent` — JSON indentation (default: `2`)
- `--no-infer` — do not infer numbers or booleans
- `-o`, `--output` — write to a file instead of stdout

Without a file argument the tool reads from stdin, so it drops easily into a pipeline.
