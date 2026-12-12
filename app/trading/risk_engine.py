"""
Central risk engine: the parts of risk control that sit above any single strategy.

- Kill switch: stops new orders; persisted, so it survives restarts until you clear it.
- Circuit breakers that halt new orders by themselves:
    * consecutive broker errors (default 3),
    * portfolio drawdown from the peak of the saved equity curve (default 10% of capital),
  and a soft block (no halt) when the live price feed for a symbol is stale.
- Strategies and the AI cannot change or bypass any of this.
"""

import time as _time
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class RiskEngine:
    capital: float
    max_drawdown_pct: float = 10.0
    max_broker_errors: int = 3
    stale_after_seconds: float = 60.0
    feed_grace_seconds: float = 120.0
    halted: bool = False
    reason: str = ""
    broker_errors: int = 0
    equity: float = 0.0            # cumulative net P&L of closed trades (this mode)
    peak: float = 0.0
    last_tick: dict = field(default_factory=dict)
    feed_started: Optional[float] = None
    persist: Optional[object] = None   # async callable(halted: bool, reason: str)

    # --------------------------------------------------------------- state

    async def halt(self, reason: str):
        if self.halted and self.reason == reason:
            return
        self.halted, self.reason = True, reason
        if self.persist:
            await self.persist(True, reason)

    async def resume(self):
        self.halted, self.reason, self.broker_errors = False, "", 0
        if self.persist:
            await self.persist(False, "")

    def load_equity(self, nets: list[float]):
        eq = peak = 0.0
        for n in nets:
            eq += n
            peak = max(peak, eq)
        self.equity, self.peak = eq, peak

    @property
    def drawdown(self) -> float:
        return max(0.0, self.peak - self.equity)

    # --------------------------------------------------------------- events

    async def trade_closed(self, net: float):
        self.equity += net
        self.peak = max(self.peak, self.equity)
        limit = self.capital * self.max_drawdown_pct / 100
        if self.drawdown >= limit:
            await self.halt(f"Portfolio drawdown ₹{self.drawdown:,.0f} reached the limit "
                            f"({self.max_drawdown_pct}% of capital = ₹{limit:,.0f})")

    async def broker_error(self, what: str):
        self.broker_errors += 1
        if self.broker_errors >= self.max_broker_errors:
            await self.halt(f"{self.broker_errors} broker errors in a row (last: {what})")

    def broker_ok(self):
        self.broker_errors = 0

    def feed_started_now(self):
        self.feed_started = _time.monotonic()

    def tick(self, symbol: str, mono: Optional[float] = None):
        self.last_tick[symbol] = _time.monotonic() if mono is None else mono

    def stale(self, symbol: str, mono: Optional[float] = None) -> bool:
        """True when the live feed is running but this symbol has had no tick for a while."""
        if self.feed_started is None:
            return False                      # no live feed (e.g. tests, or data via history only)
        now = _time.monotonic() if mono is None else mono
        last = self.last_tick.get(symbol)
        if last is None:
            return now - self.feed_started > self.feed_grace_seconds
        return now - last > self.stale_after_seconds

    # --------------------------------------------------------------- gate

    def gate(self) -> tuple[bool, str]:
        if self.halted:
            return False, f"Trading halted: {self.reason}. Clear it with resume when it is safe."
        return True, "ok"

    def status(self) -> dict:
        return {"halted": self.halted, "reason": self.reason, "broker_errors": self.broker_errors,
                "equity": round(self.equity, 2), "peak": round(self.peak, 2), "drawdown": round(self.drawdown, 2),
                "drawdown_limit": round(self.capital * self.max_drawdown_pct / 100, 2)}
