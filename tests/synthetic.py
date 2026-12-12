"""Made-up 5-minute candles for tests (random walk, NSE session times). Not market data."""

import random
from datetime import date, datetime, time, timedelta

from app.trading.rules import IST


def trading_days(start: date, n: int) -> list[date]:
    days, d = [], start
    while len(days) < n:
        if d.weekday() < 5:
            days.append(d)
        d += timedelta(days=1)
    return days


def random_walk(days: int = 20, start: date = date(2026, 6, 1), price: float = 1000.0, seed: int = 1,
                vol: float = 0.0015) -> list[dict]:
    rng = random.Random(seed)
    out = []
    for d in trading_days(start, days):
        t = datetime.combine(d, time(9, 15), tzinfo=IST)
        for _ in range(75):                      # 9:15 to 15:25
            o = price
            moves = [o * (1 + rng.gauss(0, vol)) for _ in range(4)]
            c = moves[-1]
            out.append({"time": t.isoformat(), "open": round(o, 2), "high": round(max(o, *moves), 2),
                        "low": round(min(o, *moves), 2), "close": round(c, 2), "volume": rng.randint(1000, 5000)})
            price = c
            t += timedelta(minutes=5)
    return out
