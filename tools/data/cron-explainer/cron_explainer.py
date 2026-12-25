#!/usr/bin/env python3
"""Explain a five-field cron expression and show its next run times."""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta

FIELD_INFO = [
    ("minute", 0, 59, None),
    ("hour", 0, 23, None),
    ("day of month", 1, 31, None),
    ("month", 1, 12, {"JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6, "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12}),
    ("day of week", 0, 7, {"SUN": 0, "MON": 1, "TUE": 2, "WED": 3, "THU": 4, "FRI": 5, "SAT": 6}),
]
MONTH_NAMES = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAY_NAMES = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
MAX_SEARCH_DAYS = 366 * 4 + 2


@dataclass(frozen=True)
class CronSchedule:
    minutes: frozenset
    hours: frozenset
    days_of_month: frozenset
    months: frozenset
    days_of_week: frozenset  # 0 = Sunday .. 6 = Saturday
    dom_restricted: bool
    dow_restricted: bool


def _value(token: str, lo: int, hi: int, names, field: str) -> int:
    text = token.strip().upper()
    if names and text in names:
        return names[text]
    if not text.isdigit():
        raise ValueError(f"{field}: unknown value {token!r}")
    value = int(text)
    if not lo <= value <= hi:
        raise ValueError(f"{field}: value {value} is outside {lo}-{hi}")
    return value


def parse_field(field_text: str, lo: int, hi: int, names=None, field: str = "field") -> set:
    """Parse one cron field (supports ``*``, lists, ranges, steps, and names)."""
    raw = str(field_text or "").strip()
    if not raw:
        raise ValueError(f"{field}: empty field")
    values: set = set()
    for item in raw.split(","):
        item = item.strip()
        if not item:
            raise ValueError(f"{field}: empty list item in {field_text!r}")
        base, slash, step_text = item.partition("/")
        step = 1
        if slash:
            if not step_text.isdigit() or int(step_text) < 1:
                raise ValueError(f"{field}: step must be a positive number in {item!r}")
            step = int(step_text)
        if base == "*":
            start, end = lo, hi
        elif "-" in base:
            start_text, _, end_text = base.partition("-")
            start = _value(start_text, lo, hi, names, field)
            end = _value(end_text, lo, hi, names, field)
            if end < start:
                raise ValueError(f"{field}: range {base!r} ends before it starts")
        else:
            start = _value(base, lo, hi, names, field)
            end = hi if slash else start
        values.update(range(start, end + 1, step))
    return values


def parse_expression(expression: str) -> CronSchedule:
    """Parse a five-field cron expression into a CronSchedule."""
    fields = str(expression or "").split()
    if len(fields) != 5:
        raise ValueError(f"expected 5 fields (minute hour day-of-month month day-of-week), got {len(fields)}: {expression!r}")
    parsed = []
    for text, (name, lo, hi, names) in zip(fields, FIELD_INFO):
        parsed.append(parse_field(text, lo, hi, names, name))
    days_of_week = {0 if value == 7 else value for value in parsed[4]}
    return CronSchedule(
        minutes=frozenset(parsed[0]),
        hours=frozenset(parsed[1]),
        days_of_month=frozenset(parsed[2]),
        months=frozenset(parsed[3]),
        days_of_week=frozenset(days_of_week),
        dom_restricted=fields[2] not in ("*", "*/1"),
        dow_restricted=fields[4] not in ("*", "*/1"),
    )


def _day_matches(schedule: CronSchedule, day) -> bool:
    dom_match = day.day in schedule.days_of_month
    cron_dow = (day.weekday() + 1) % 7  # Python Mon=0..Sun=6 -> cron Sun=0..Sat=6
    dow_match = cron_dow in schedule.days_of_week
    if schedule.dom_restricted and schedule.dow_restricted:
        # Vixie cron rule: when both day fields are restricted, either match runs the job.
        return dom_match or dow_match
    if schedule.dom_restricted:
        return dom_match
    if schedule.dow_restricted:
        return dow_match
    return True


def next_runs(expression: str, start: datetime, count: int = 5) -> list:
    """Return the next *count* run times strictly after *start* (naive local time).

    Searches up to about four years ahead, so impossible schedules such as
    February 31st simply return fewer (or no) results.
    """
    if count < 1:
        raise ValueError("count must be at least 1")
    schedule = parse_expression(expression)
    floor = start.replace(second=0, microsecond=0)
    found: list[datetime] = []
    first_day = (floor + timedelta(minutes=1)).date()
    for offset in range(MAX_SEARCH_DAYS):
        day = first_day + timedelta(days=offset)
        if day.month not in schedule.months or not _day_matches(schedule, day):
            continue
        for hour in sorted(schedule.hours):
            for minute in sorted(schedule.minutes):
                moment = datetime(day.year, day.month, day.day, hour, minute)
                if moment > floor:
                    found.append(moment)
                    if len(found) >= count:
                        return found
    return found


def _step_of(values, lo: int):
    ordered = sorted(values)
    if len(ordered) < 3:
        return None
    step = ordered[1] - ordered[0]
    if step <= 1 or ordered[0] != lo:
        return None
    return step if all(b - a == step for a, b in zip(ordered, ordered[1:])) else None


def describe(expression: str) -> str:
    """Explain a cron expression in plain English."""
    schedule = parse_expression(expression)
    full_minute = schedule.minutes == set(range(60))
    full_hour = schedule.hours == set(range(24))

    step = _step_of(schedule.minutes, 0)
    if full_minute and full_hour:
        time_text = "every minute"
    elif step and full_hour:
        time_text = f"every {step} minutes"
    elif schedule.minutes == {0} and len(schedule.hours) == 1:
        time_text = f"at {next(iter(schedule.hours)):02d}:00"
    elif full_hour:
        time_text = "at minutes " + ", ".join(str(m) for m in sorted(schedule.minutes)) + " of every hour"
    elif len(schedule.hours) == 1 and len(schedule.minutes) == 1:
        time_text = f"at {next(iter(schedule.hours)):02d}:{next(iter(schedule.minutes)):02d}"
    else:
        time_text = (
            "at minutes " + ", ".join(str(m) for m in sorted(schedule.minutes))
            + " during hours " + ", ".join(str(h) for h in sorted(schedule.hours))
        )

    dom_text = ", ".join(str(d) for d in sorted(schedule.days_of_month))
    dow_order = [1, 2, 3, 4, 5, 6, 0]  # Mon..Sun for readability
    dow_text = ", ".join(DAY_NAMES[d] for d in dow_order if d in schedule.days_of_week)
    if schedule.dom_restricted and schedule.dow_restricted:
        day_text = f"on day {dom_text} of the month or on {dow_text} (either match runs it)"
    elif schedule.dom_restricted:
        day_text = f"on day {dom_text} of the month"
    elif schedule.dow_restricted:
        day_text = f"on {dow_text}"
    else:
        day_text = "every day"

    if schedule.months == set(range(1, 13)):
        month_text = "every month"
    else:
        month_text = "in " + ", ".join(MONTH_NAMES[m] for m in sorted(schedule.months))

    return f"Runs {time_text} {day_text}, {month_text}"


def _parse_start(text: str) -> datetime:
    raw = str(text or "").strip()
    normalized = raw[:-1] + "+00:00" if raw.endswith(("Z", "z")) else raw
    try:
        moment = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise ValueError(f"invalid --from date/time: {text!r}") from exc
    return moment.replace(tzinfo=None)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Explain a cron expression and show its next run times.")
    parser.add_argument("expression", nargs="+", help="Cron expression, for example: \"0 9 * * MON-FRI\"")
    parser.add_argument("--count", type=int, default=5, help="How many next runs to show (default: 5)")
    parser.add_argument("--from", dest="start", help="ISO date/time to count from (default: now)")
    parser.add_argument("--describe-only", action="store_true", help="Only print the explanation")
    args = parser.parse_args(argv)
    expression = " ".join(args.expression)
    try:
        print(describe(expression))
        if not args.describe_only:
            start = _parse_start(args.start) if args.start else datetime.now().replace(second=0, microsecond=0)
            runs = next_runs(expression, start, args.count)
            print("Next runs:")
            if runs:
                for moment in runs:
                    print(f"  {moment:%Y-%m-%d %H:%M}")
            else:
                print("  (none in the next four years)")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
