# TOML to JSON

Convert a TOML file (the format most Python project configs use) into JSON, reading from a file or stdin. TOML dates and times come out as ISO 8601 strings, since JSON has no date type of its own.

```bash
python3 tools/data/toml-to-json/toml_to_json.py pyproject.toml
python3 tools/data/toml-to-json/toml_to_json.py settings.toml --sort-keys -o settings.json
```
