# Cron Explainer

Reads a standard five-field cron expression (`minute hour day-of-month month day-of-week`), explains it in plain English, and lists the next run times. Supports `*`, lists, ranges, steps, and the `JAN`–`DEC` / `SUN`–`SAT` names (Sunday is both 0 and 7). When both day fields are restricted, the usual cron rule applies: a match on either one runs the job. Times are naive local wall-clock times.

```bash
python3 tools/data/cron-explainer/cron_explainer.py "0 9 * * MON-FRI"
python3 tools/data/cron-explainer/cron_explainer.py "*/15 * * * *" --from 2026-12-25T18:00:00 --count 3
```
