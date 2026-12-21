"""Illustrative business-hours SLA helper. No request records or user data are embedded."""
from datetime import date, datetime, time, timedelta


def business_minutes_between(start: datetime, end: datetime, holidays: set[date] | None = None,
                             day_start: time = time(9, 0), day_end: time = time(17, 0)) -> int:
    """Count weekday minutes inside a daily service window; confirm local rules first."""
    if end <= start:
        return 0
    holidays = holidays or set()
    total = 0
    current = start.date()
    while current <= end.date():
        if current.weekday() < 5 and current not in holidays:
            window_start = datetime.combine(current, day_start, tzinfo=start.tzinfo)
            window_end = datetime.combine(current, day_end, tzinfo=start.tzinfo)
            overlap_start = max(start, window_start)
            overlap_end = min(end, window_end)
            if overlap_end > overlap_start:
                total += int((overlap_end - overlap_start).total_seconds() // 60)
        current += timedelta(days=1)
    return total


if __name__ == "__main__":
    # Synthetic smoke test: 2 working hours, then a weekend boundary.
    synthetic_start = datetime(2026, 1, 5, 16, 0)
    synthetic_end = datetime(2026, 1, 6, 10, 0)
    print(f"synthetic business minutes: {business_minutes_between(synthetic_start, synthetic_end)}")
