"""
Trading rules that do not need a broker: India market time, position size,
risk limits, candles and indicators. Pure functions and small classes, so every
rule has a unit test.
"""

from dataclasses import dataclass, field
from datetime import datetime, time
from typing import Optional
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")

MARKET_OPEN = time(9, 15)
MARKET_CLOSE = time(15, 30)
NO_ENTRY_BEFORE = time(9, 30)     # first 15 minutes are noisy
NO_ENTRY_AFTER = time(15, 0)      # leave time to exit before the square-off


def now_ist() -> datetime:
    return datetime.now(IST)


def to_ist(dt: datetime) -> datetime:
    """A naive datetime is taken as UTC (servers run in UTC)."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo("UTC"))
    return dt.astimezone(IST)


def is_weekday(dt: datetime) -> bool:
    return to_ist(dt).weekday() < 5


def market_open(dt: datetime) -> bool:
    """NSE equity session, Monday to Friday 9:15-15:30 IST. Exchange holidays are not known here."""
    d = to_ist(dt)
    return is_weekday(d) and MARKET_OPEN <= d.time() < MARKET_CLOSE


def entry_window(dt: datetime, last_entry: time = NO_ENTRY_AFTER) -> tuple[bool, str]:
    d = to_ist(dt)
    if not is_weekday(d):
        return False, "Market closed (weekend)"
    t = d.time()
    if t < MARKET_OPEN or t >= MARKET_CLOSE:
        return False, "Market closed"
    if t < NO_ENTRY_BEFORE:
        return False, "No new trades in the first 15 minutes (9:15-9:30 IST)"
    if t >= last_entry:
        return False, f"No new trades after {last_entry.strftime('%H:%M')} IST"
    return True, "ok"


def parse_hhmm(value: str, default: time) -> time:
    try:
        h, m = value.split(":")
        return time(int(h), int(m))
    except (ValueError, AttributeError):
        return default


# ---------------------------------------------------------------------------
# Position size
# ---------------------------------------------------------------------------

def position_size(entry: float, sl: float, capital: float, risk_pct: float, max_capital: float) -> int:
    """
    Shares to buy so that hitting the stop-loss loses at most risk_pct % of capital,
    and the position costs no more than max_capital. 0 means do not trade.
    """
    if entry <= 0 or sl <= 0 or capital <= 0 or risk_pct <= 0 or max_capital <= 0:
        return 0
    per_share_risk = abs(entry - sl)
    if per_share_risk <= 0:
        return 0
    by_risk = int((capital * risk_pct / 100) // per_share_risk)
    by_cash = int(max_capital // entry)
    return max(0, min(by_risk, by_cash))


# ---------------------------------------------------------------------------
# Risk limits
# ---------------------------------------------------------------------------

@dataclass
class RiskGuard:
    max_capital: float
    max_daily_loss: float
    max_positions: int
    min_rr: float = 1.5
    realised_pnl: float = 0.0          # closed trades today (negative = loss)
    unrealised_pnl: float = 0.0        # open trades, marked to market
    open_positions: int = 0
    day: Optional[str] = None

    def roll_day(self, dt: datetime) -> None:
        """Reset the counters when a new trading day starts (IST date)."""
        today = to_ist(dt).date().isoformat()
        if self.day != today:
            self.day = today
            self.realised_pnl = 0.0
            self.unrealised_pnl = 0.0
            self.open_positions = 0

    @property
    def day_loss(self) -> float:
        """Today's loss as a positive number (0 when in profit). Open losses count too."""
        return max(0.0, -(self.realised_pnl + min(0.0, self.unrealised_pnl)))

    def can_open(self, dt: datetime, last_entry: time = NO_ENTRY_AFTER) -> tuple[bool, str]:
        self.roll_day(dt)
        ok, why = entry_window(dt, last_entry)
        if not ok:
            return False, why
        if self.day_loss >= self.max_daily_loss:
            return False, f"Daily loss limit reached: ₹{self.day_loss:,.0f} of ₹{self.max_daily_loss:,.0f}"
        if self.open_positions >= self.max_positions:
            return False, f"Already {self.open_positions} open positions (limit {self.max_positions})"
        return True, "ok"

    def check_levels(self, action: str, entry: float, target: float, sl: float) -> tuple[bool, str]:
        if action not in ("BUY", "SELL"):
            return False, "Not a trade"
        if entry <= 0 or target <= 0 or sl <= 0:
            return False, "Invalid price levels"
        # The stop must be on the losing side and the target on the winning side.
        if action == "BUY" and not (sl < entry < target):
            return False, "For a BUY the stop-loss must be below entry and the target above it"
        if action == "SELL" and not (target < entry < sl):
            return False, "For a SELL the stop-loss must be above entry and the target below it"
        rr = abs(target - entry) / abs(entry - sl)
        if rr < self.min_rr:
            return False, f"Risk/reward {rr:.2f} below minimum {self.min_rr}"
        return True, "ok"

    def opened(self) -> None:
        self.open_positions += 1

    def closed(self, pnl: float) -> None:
        self.open_positions = max(0, self.open_positions - 1)
        self.realised_pnl += pnl


def trade_pnl(side: str, qty: int, entry: float, exit_price: float) -> float:
    sign = 1 if side == "BUY" else -1
    return round(sign * (exit_price - entry) * qty, 2)


# ---------------------------------------------------------------------------
# Candles and indicators
# ---------------------------------------------------------------------------

@dataclass
class Candle:
    """Builds OHLCV candles from ticks. Volume from Kite is the day's running total, so
    each tick adds only the increase since the previous tick."""
    interval: int = 300
    open: float = 0.0
    high: float = 0.0
    low: float = 0.0
    close: float = 0.0
    volume: int = 0
    start: Optional[float] = None
    last_cum_volume: Optional[int] = None
    closed: list = field(default_factory=list)
    max_keep: int = 200

    def tick(self, price: float, cum_volume: int, ts: float) -> None:
        delta = 0
        if self.last_cum_volume is not None and cum_volume >= self.last_cum_volume:
            delta = cum_volume - self.last_cum_volume
        self.last_cum_volume = cum_volume
        # Candles start on interval boundaries (9:15:00, 9:20:00 ...), like the broker's.
        bucket = ts - (ts % self.interval)
        if self.start is None or bucket > self.start:
            if self.start is not None:
                self.closed.append({
                    "time": datetime.fromtimestamp(self.start, IST).isoformat(),
                    "open": round(self.open, 2), "high": round(self.high, 2),
                    "low": round(self.low, 2), "close": round(self.close, 2),
                    "volume": int(self.volume),
                })
                del self.closed[:-self.max_keep]
            self.start = bucket
            self.open = self.high = self.low = self.close = price
            self.volume = delta
            return
        self.high = max(self.high, price)
        self.low = min(self.low, price)
        self.close = price
        self.volume += delta

    def last_n(self, n: int = 50) -> list:
        return self.closed[-n:]


def ema(prices: list[float], period: int) -> float:
    if not prices:
        return 0.0
    if len(prices) < period:
        return round(prices[-1], 2)
    k = 2 / (period + 1)
    val = sum(prices[:period]) / period   # seed with the simple average
    for p in prices[period:]:
        val = p * k + val * (1 - k)
    return round(val, 2)


def rsi(prices: list[float], period: int = 14) -> float:
    if len(prices) < period + 1:
        return 50.0
    gains, losses = [], []
    for a, b in zip(prices[:-1], prices[1:]):
        d = b - a
        gains.append(max(d, 0))
        losses.append(max(-d, 0))
    avg_g = sum(gains[-period:]) / period
    avg_l = sum(losses[-period:]) / period
    if avg_l == 0:
        return 100.0 if avg_g > 0 else 50.0
    return round(100 - (100 / (1 + avg_g / avg_l)), 1)


def vwap(candles: list[dict]) -> float:
    tv, v = 0.0, 0
    for c in candles:
        tv += (c["high"] + c["low"] + c["close"]) / 3 * c["volume"]
        v += c["volume"]
    return round(tv / v, 2) if v else 0.0
