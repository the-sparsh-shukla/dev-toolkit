# JSON Pretty

Pretty-print, validate, or minify JSON from a file or standard input. Handy for config files, API responses, and logs.

## Usage

```bash
# Pretty-print a file (2-space indent by default)
python3 json_pretty.py data.json

# Read from stdin
cat data.json | python3 json_pretty.py

# Sort keys alphabetically and use a 4-space indent
python3 json_pretty.py data.json --sort-keys --indent 4

# Minify to a single line
python3 json_pretty.py data.json --minify

# Just check whether the JSON is valid
python3 json_pretty.py data.json --check

# Write the result to a file instead of stdout
python3 json_pretty.py data.json --output pretty.json
```

Invalid JSON prints a clear error to stderr and exits with code 2, so it is safe to use in scripts.

## Requirements

Python 3.9+ (standard library only, nothing to install).
