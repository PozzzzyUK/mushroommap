# === Stage 14: Быстрые фильтры ===
# Project: MushroomMap
from datetime import datetime

TODAY = datetime.now()
WEEK_DAYS = 7


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if value is None:
        return None
    try:
        return datetime.fromisoformat(value)
    except (ValueError, TypeError):
        return None


def filter_today(records):
    results = []
    for record in records:
        date = _parse_date(getattr(record, "date", None))
        if date is not None and date.year == TODAY.year and date.month == TODAY.month and date.day == TODAY.day:
            results.append(record)
    return results


def filter_this_week(records):
    today = TODAY
    monday = today - timedelta(days=today.weekday())
    saturday = monday + WEEK_DAYS - 1
    results = []
    for record in records:
        date = _parse_date(getattr(record, "date", None))
        if date is not None and monday <= date <= saturday:
            results.append(record)
    return results


def filter_overdue(records):
    results = []
    for record in records:
        date = _parse_date(getattr(record, "date", None))
        if date is not None and date < TODAY:
            results.append(record)
    return results


def apply_fast_filters(records, filters):
    if not filters:
        return list(records)
    selected = list(records)
    for name in filters:
        if name == "today":
            selected = filter_today(selected)
        elif name == "this_week":
            selected = filter_this_week(selected)
        elif name == "overdue":
            selected = filter_overdue(selected)
    return selected
