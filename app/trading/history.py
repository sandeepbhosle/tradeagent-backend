"""
5-minute candles for the backtest: from Kite's historical API (cached on disk, one CSV
per symbol per month), or from CSV files you supply.

CSV columns: time,open,high,low,close,volume  (time in ISO format, e.g. 2026-11-02T09:15:00+05:30)
"""

import asyncio
import csv
import logging
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Iterable

from app.trading.rules import IST

logger = logging.getLogger("tradeagent.history")
FIELDS = ["time", "open", "high", "low", "close", "volume"]


def months(start: date, end: date) -> Iterable[tuple[date, date]]:
    d = start.replace(day=1)
    while d <= end:
        nxt = (d.replace(day=28) + timedelta(days=4)).replace(day=1)
        yield max(d, start), min(nxt - timedelta(days=1), end)
        d = nxt


def read_csv(path: Path) -> list[dict]:
    with open(path, newline="") as f:
        return [{k: row[k] for k in FIELDS} for row in csv.DictReader(f)]


def write_csv(path: Path, candles: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for c in candles:
            w.writerow({k: c[k] for k in FIELDS})
    tmp.replace(path)


def in_range(candles: list[dict], start: date, end: date) -> list[dict]:
    out = []
    for c in candles:
        t = c["time"] if isinstance(c["time"], datetime) else datetime.fromisoformat(str(c["time"]))
        d = (t if t.tzinfo else t.replace(tzinfo=IST)).astimezone(IST).date()
        if start <= d <= end:
            out.append(c)
    return out


def from_csv_dir(directory: Path, symbols: list[str], start: date, end: date) -> dict[str, list[dict]]:
    """Your own files: <directory>/<SYMBOL>.csv"""
    out = {}
    for s in symbols:
        p = Path(directory) / f"{s}.csv"
        if not p.exists():
            raise FileNotFoundError(f"No candle file for {s}: {p}")
        out[s] = in_range(read_csv(p), start, end)
    return out


async def from_kite(kite, symbols: list[str], start: date, end: date, cache_dir: Path,
                    today: date | None = None) -> dict[str, list[dict]]:
    """Downloads what is missing from Kite (one request per symbol per month) and caches
    finished months. The current month is always fetched again."""
    today = today or datetime.now(IST).date()
    rows = await asyncio.to_thread(kite.instruments, "NSE")
    tokens = {r["tradingsymbol"]: int(r["instrument_token"]) for r in rows}
    out = {}
    for s in symbols:
        if s not in tokens:
            raise ValueError(f"{s} was not found on NSE")
        candles: list[dict] = []
        for m_start, m_end in months(start, end):
            path = Path(cache_dir) / s / f"{m_start:%Y-%m}.csv"
            month_done = (m_start.replace(day=28) + timedelta(days=4)).replace(day=1) <= today
            if path.exists() and month_done:
                candles += in_range(read_csv(path), m_start, m_end)
                continue
            first = m_start.replace(day=1)
            last = min((first.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1), today)
            raw = await asyncio.to_thread(kite.historical_data, tokens[s],
                                          datetime.combine(first, datetime.min.time()),
                                          datetime.combine(last, datetime.max.time().replace(microsecond=0)), "5minute")
            month = [{"time": (c["date"] if isinstance(c["date"], datetime) else datetime.fromisoformat(str(c["date"]))).isoformat(),
                      "open": c["open"], "high": c["high"], "low": c["low"], "close": c["close"], "volume": c["volume"]}
                     for c in raw]
            if month_done:
                write_csv(path, month)
            candles += in_range(month, m_start, m_end)
            await asyncio.sleep(0.4)     # Kite allows about 3 historical requests a second
        out[s] = candles
        logger.info(f"{s}: {len(candles)} candles")
    return out
