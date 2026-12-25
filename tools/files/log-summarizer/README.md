# Log Summarizer

Reads an Apache or Nginx access log in the common log format and summarizes it: parsed vs unparsed lines, status-code classes (2xx, 4xx, ...), methods, total bytes sent, and the busiest paths and IPs. Lines that do not match the format are counted instead of breaking the run, and a `-` byte field counts as zero bytes.

```bash
python3 tools/files/log-summarizer/log_summarizer.py /var/log/nginx/access.log --top 10
python3 tools/files/log-summarizer/log_summarizer.py access.log --json
```
