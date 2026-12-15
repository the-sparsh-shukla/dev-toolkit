# JSON Diff

Compare two JSON files and print exactly what changed: added keys or items (`+`), removed ones (`-`), and value changes (`~ old -> new`), with dotted paths like `$.user.tags[1]` so you can find each change fast. Identical files print `No differences`.

## Usage

```bash
python3 tools/data/json-diff/json_diff.py before.json after.json
python3 tools/data/json-diff/json_diff.py expected.json actual.json -o diff.txt
```

Handy for checking API responses, config files, and generated output against what you expected.
