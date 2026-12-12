"""Made-up daily ETF prices for tests (random walks with chosen drift and volatility). Not market data."""

import math
import random
from datetime import date, timedelta


def business_days(start: date, n: int) -> list[str]:
    out, d = [], start
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += timedelta(days=1)
    return out


def walk(days: list[str], drift: float, vol: float, seed: int, start_price: float = 100.0) -> list[dict]:
    rng = random.Random(seed)
    p, out = start_price, []
    for d in days:
        p *= math.exp(drift / 252 - vol * vol / 504 + rng.gauss(0, vol / math.sqrt(252)))
        out.append({"date": d, "close": round(p, 4)})
    return out


def universe_bars(years: int = 8, seed: int = 1) -> dict:
    days = business_days(date(2015, 1, 2), years * 252)
    spec = {"SPY": (.09, .17), "QQQ": (.11, .22), "IWM": (.06, .22), "EFA": (.04, .17), "EEM": (.03, .21),
            "TLT": (.02, .14), "IEF": (.02, .07), "GLD": (.04, .15), "DBC": (.01, .2), "VNQ": (.05, .2)}
    bars = {s: walk(days, m, v, seed * 100 + i) for i, (s, (m, v)) in enumerate(spec.items())}
    late = days[-2 * 252:]                         # crypto ETFs start late, like the real ones
    bars["IBIT"] = walk(late, .3, .55, seed * 100 + 50, 30)
    bars["ETHA"] = walk(late, .2, .7, seed * 100 + 51, 20)
    bars["SGOV"] = walk(days, .04, .003, seed * 100 + 52)
    return bars
