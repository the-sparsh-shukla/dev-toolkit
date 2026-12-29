# Bytes Converter

Turn a raw byte count into something readable (`1536` becomes `1.5 KiB`), and parse sizes like `1.5KiB` or `2MB` back into plain bytes. Binary units are powers of 1024 and decimal units are powers of 1000, so the two are never silently mixed up.

```bash
python3 tools/data/bytes-converter/bytes_converter.py 1048576
python3 tools/data/bytes-converter/bytes_converter.py 2000000 --decimal
python3 tools/data/bytes-converter/bytes_converter.py "1.5 KiB" --parse
```
