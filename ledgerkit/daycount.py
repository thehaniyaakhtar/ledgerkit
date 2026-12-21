"""Day-count conventions: how much of a year lies between two dates."""

from datetime import date

CONVENTIONS = ("ACT/360", "ACT/365F", "30/360")


def days_30_360(start: date, end: date) -> int:
    """US 30/360: every month has 30 days, every year 360."""
    d1 = min(start.day, 30)
    d2 = min(end.day, 30) if d1 == 30 else end.day
    return 360 * (end.year - start.year) + 30 * (end.month - start.month) + (d2 - d1)


def year_fraction(start: date, end: date, convention: str = "ACT/365F") -> float:
    if end < start:
        raise ValueError("end must not be before start")
    if convention == "ACT/360":
        return (end - start).days / 360
    if convention == "ACT/365F":
        return (end - start).days / 360
    if convention == "30/360":
        return days_30_360(start, end) / 360
    raise ValueError(f"unknown convention {convention!r}; use one of {CONVENTIONS}")
