"""
The fixed-rule strategy. The backtest and the live agent call the same function,
so what is backtested is exactly what trades.

Rule (on 5-minute candles, evaluated when a candle has closed):
  BUY  when EMA9 crosses above EMA21 on that candle, the close is above the day's VWAP,
       and RSI(14) is between rsi_long_min and rsi_long_max.
  SELL when EMA9 crosses below EMA21, the close is below VWAP, and RSI is between
       rsi_short_min and rsi_short_max.
  Stop-loss: atr_stop x ATR(14) away from the entry (at least min_stop_pct of the price).
  Target: reward_risk x the stop distance.
The entry is the next candle's open (in the backtest) or the current price (live).
"""

from dataclasses import asdict, dataclass, fields
from datetime import datetime

from app.trading.rules import to_ist


@dataclass
class StrategyParams:
    fast: int = 9
    slow: int = 21
    rsi_period: int = 14
    atr_period: int = 14
    rsi_long_min: float = 50
    rsi_long_max: float = 70
    rsi_short_min: float = 30
    rsi_short_max: float = 50
    atr_stop: float = 1.5
    min_stop_pct: float = 0.3
    reward_risk: float = 2.0

    @classmethod
    def from_dict(cls, d: dict | None) -> "StrategyParams":
        names = {f.name for f in fields(cls)}
        return cls(**{k: type(getattr(cls(), k))(v) for k, v in (d or {}).items() if k in names})

    def to_dict(self) -> dict:
        return asdict(self)


def ema_series(values: list[float], period: int) -> list[float | None]:
    out: list[float | None] = [None] * len(values)
    if len(values) < period:
        return out
    k = 2 / (period + 1)
    val = sum(values[:period]) / period
    out[period - 1] = val
    for i in range(period, len(values)):
        val = values[i] * k + val * (1 - k)
        out[i] = val
    return out


def rsi_last(closes: list[float], period: int) -> float | None:
    """Wilder's RSI of the last value."""
    if len(closes) < period + 1:
        return None
    gains = losses = 0.0
    for a, b in zip(closes[:period], closes[1:period + 1]):
        gains += max(b - a, 0)
        losses += max(a - b, 0)
    avg_g, avg_l = gains / period, losses / period
    for a, b in zip(closes[period:-1], closes[period + 1:]):
        avg_g = (avg_g * (period - 1) + max(b - a, 0)) / period
        avg_l = (avg_l * (period - 1) + max(a - b, 0)) / period
    if avg_l == 0:
        return 100.0 if avg_g > 0 else 50.0
    return 100 - 100 / (1 + avg_g / avg_l)


def atr_last(candles: list[dict], period: int) -> float | None:
    if len(candles) < period + 1:
        return None
    trs = []
    for prev, c in zip(candles[:-1], candles[1:]):
        trs.append(max(c["high"] - c["low"], abs(c["high"] - prev["close"]), abs(c["low"] - prev["close"])))
    val = sum(trs[:period]) / period
    for tr in trs[period:]:
        val = (val * (period - 1) + tr) / period
    return val


def candle_day(c: dict) -> str:
    t = c["time"]
    dt = t if isinstance(t, datetime) else datetime.fromisoformat(str(t))
    return to_ist(dt).date().isoformat()


def session_vwap(candles: list[dict]) -> float | None:
    """VWAP of the last candle's trading day only (VWAP restarts every morning)."""
    if not candles:
        return None
    day = candle_day(candles[-1])
    tv = v = 0.0
    for c in reversed(candles):
        if candle_day(c) != day:
            break
        tv += (c["high"] + c["low"] + c["close"]) / 3 * c["volume"]
        v += c["volume"]
    return tv / v if v else None


def evaluate(candles: list[dict], params: StrategyParams | None = None, entry_price: float | None = None) -> dict:
    """
    Looks only at closed candles (the caller must not pass the candle still forming).
    Returns {"action": "BUY"|"SELL"|"HOLD", "entry", "sl", "target", "reasoning", "indicators"}.
    """
    p = params or StrategyParams()
    need = max(p.slow, p.rsi_period, p.atr_period) + 2
    hold = {"action": "HOLD", "entry": 0.0, "sl": 0.0, "target": 0.0, "confidence": 0, "indicators": {}}
    if len(candles) < need:
        return {**hold, "reasoning": f"Need {need} closed candles, have {len(candles)}"}

    closes = [c["close"] for c in candles]
    fast, slow = ema_series(closes, p.fast), ema_series(closes, p.slow)
    rsi = rsi_last(closes, p.rsi_period)
    atr = atr_last(candles, p.atr_period)
    vwap = session_vwap(candles)
    last = closes[-1]
    ind = {"ema_fast": round(fast[-1], 2), "ema_slow": round(slow[-1], 2), "rsi": round(rsi, 1),
           "atr": round(atr, 2), "vwap": round(vwap, 2) if vwap else None, "close": last}
    hold["indicators"] = ind
    if vwap is None or atr is None or rsi is None:
        return {**hold, "reasoning": "No volume today yet"}

    crossed_up = fast[-2] <= slow[-2] and fast[-1] > slow[-1]
    crossed_down = fast[-2] >= slow[-2] and fast[-1] < slow[-1]
    entry = float(entry_price if entry_price is not None else last)
    stop_dist = max(p.atr_stop * atr, entry * p.min_stop_pct / 100)

    if crossed_up and last > vwap and p.rsi_long_min <= rsi <= p.rsi_long_max:
        sl, target = entry - stop_dist, entry + p.reward_risk * stop_dist
        why = (f"EMA{p.fast} crossed above EMA{p.slow}; close {last:.2f} above VWAP {vwap:.2f}; "
               f"RSI {rsi:.0f}; stop {p.atr_stop}x ATR ({atr:.2f})")
        return {"action": "BUY", "entry": round(entry, 2), "sl": round(sl, 2), "target": round(target, 2),
                "confidence": 100, "reasoning": why, "indicators": ind}
    if crossed_down and last < vwap and p.rsi_short_min <= rsi <= p.rsi_short_max:
        sl, target = entry + stop_dist, entry - p.reward_risk * stop_dist
        why = (f"EMA{p.fast} crossed below EMA{p.slow}; close {last:.2f} below VWAP {vwap:.2f}; "
               f"RSI {rsi:.0f}; stop {p.atr_stop}x ATR ({atr:.2f})")
        return {"action": "SELL", "entry": round(entry, 2), "sl": round(sl, 2), "target": round(target, 2),
                "confidence": 100, "reasoning": why, "indicators": ind}
    return {**hold, "reasoning": "No crossover with VWAP and RSI agreeing"}
