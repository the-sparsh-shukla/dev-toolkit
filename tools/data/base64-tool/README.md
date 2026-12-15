# Base64 Tool

Encode text to Base64 or decode it back, optionally using the URL-safe alphabet (no `+` or `/`, so the output is safe to paste into URLs and form fields). Reads from an argument, a file, or stdin, and reports a clean error for invalid Base64 instead of a traceback.

## Usage

```bash
python3 tools/data/base64-tool/base64_tool.py encode "hello world"
python3 tools/data/base64-tool/base64_tool.py decode "aGVsbG8gd29ybGQ="
python3 tools/data/base64-tool/base64_tool.py encode --file notes.txt --urlsafe
```

## Options

- `--file` — read input from a file
- `--urlsafe` — use the URL-safe Base64 alphabet
- `-o`, `--output` — write the result to a file
