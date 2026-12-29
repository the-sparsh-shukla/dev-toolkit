# Duration Tool

Parse durations in the shapes people actually type — `1h30m15s`, `90m`, `01:30:00`, or a bare number of seconds — into seconds, and format a second count back into compact pieces like `1d 1h 1m 1s`.

```bash
python3 tools/data/duration-tool/duration_tool.py "1h30m"
python3 tools/data/duration-tool/duration_tool.py 90061 --format
```
