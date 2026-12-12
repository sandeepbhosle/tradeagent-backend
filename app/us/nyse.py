"""
US stock market calendar (NYSE rules): trading days, holidays and the 1 pm early closes.
Rules as published by NYSE; special one-off closures (e.g. a national day of mourning) are not
known in advance, so IBKR rejecting an order on such a day is still handled by the runner.
"""

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
REGULAR_CLOSE = time(16, 0)
EARLY_CLOSE = time(13, 0)


def _nth_weekday(year, month, weekday, n):
    d = date(year, month, 1)
    d += timedelta(days=(weekday - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def _last_weekday(year, month, weekday):
    d = date(year, month + 1, 1) - timedelta(days=1) if month < 12 else date(year, 12, 31)
    return d - timedelta(days=(d.weekday() - weekday) % 7)


def _easter(year):
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7  # noqa: E741
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    return date(year, month, day)


def _observed(d):
    if d.weekday() == 5:
        return d - timedelta(days=1)
    if d.weekday() == 6:
        return d + timedelta(days=1)
    return d


def holidays(year: int) -> set[date]:
    out = {
        _nth_weekday(year, 1, 0, 3),                 # Martin Luther King Jr. Day
        _nth_weekday(year, 2, 0, 3),                 # Presidents' Day
        _easter(year) - timedelta(days=2),           # Good Friday
        _last_weekday(year, 5, 0),                   # Memorial Day
        _observed(date(year, 7, 4)),                 # Independence Day
        _nth_weekday(year, 9, 0, 1),                 # Labor Day
        _nth_weekday(year, 11, 3, 4),                # Thanksgiving
        _observed(date(year, 12, 25)),               # Christmas
    }
    ny = date(year, 1, 1)
    if ny.weekday() != 5:                            # NYSE does not close the Friday before a Saturday New Year
        out.add(_observed(ny))
    if year >= 2022:
        out.add(_observed(date(year, 6, 19)))        # Juneteenth
    return out


def is_trading_day(d: date) -> bool:
    return d.weekday() < 5 and d not in holidays(d.year)


def close_time(d: date) -> time | None:
    """Closing time in New York, or None on a closed day."""
    if not is_trading_day(d):
        return None
    early = {_nth_weekday(d.year, 11, 3, 4) + timedelta(days=1)}          # day after Thanksgiving
    for m, day in ((7, 3), (12, 24)):
        x = date(d.year, m, day)
        if x.weekday() < 5:
            early.add(x)
    return EARLY_CLOSE if d in early and is_trading_day(d) else REGULAR_CLOSE


def next_trading_day(d: date) -> date:
    d += timedelta(days=1)
    while not is_trading_day(d):
        d += timedelta(days=1)
    return d


def previous_trading_day(d: date) -> date:
    d -= timedelta(days=1)
    while not is_trading_day(d):
        d -= timedelta(days=1)
    return d


def sessions_between(a: date, b: date) -> int:
    """Trading days after a, up to and including b."""
    n, d = 0, a
    while d < b:
        d = next_trading_day(d)
        n += 1
    return n


def now_ny() -> datetime:
    return datetime.now(NY)
