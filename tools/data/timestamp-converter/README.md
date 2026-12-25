# Timestamp Converter

Convert between Unix timestamps (seconds since the epoch) and ISO 8601 dates. A trailing `Z` is read as UTC, and times without an offset use the `--offset-minutes` you give (UTC by default).

```bash
python3 tools/data/timestamp-converter/timestamp_converter.py 1700000000
python3 tools/data/timestamp-converter/timestamp_converter.py 2023-11-14T22:13:20Z --to-epoch
python3 tools/data/timestamp-converter/timestamp_converter.py 0 --offset-minutes 330
```
