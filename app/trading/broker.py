"""
Broker layer. LiveBroker wraps Kite Connect (its calls block, so they run in a
thread); PaperBroker simulates fills for paper trading. The worker only talks to
this interface, which is also what the tests fake.
"""

import asyncio
import itertools
import logging
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import Optional

logger = logging.getLogger("tradeagent.broker")

# Kite order statuses that mean the order is finished.
DONE = {"COMPLETE", "CANCELLED", "REJECTED"}


@dataclass
class Instrument:
    symbol: str          # e.g. "RELIANCE"
    token: int
    tradable: bool       # False for indices (NIFTY 50 etc.): they have prices but cannot be ordered
    exchange: str = "NSE"


@dataclass
class OrderState:
    status: str          # OPEN / TRIGGER PENDING / COMPLETE / CANCELLED / REJECTED
    filled_qty: int = 0
    avg_price: float = 0.0
    note: str = ""


class Broker:
    live = False

    async def instruments(self, symbols: list[str]) -> dict[str, Instrument]: ...
    async def place_entry(self, symbol: str, side: str, qty: int, price: float, tag: str) -> str: ...
    async def place_stop(self, symbol: str, side: str, qty: int, trigger: float, tag: str) -> str: ...
    async def exit_market(self, symbol: str, side: str, qty: int, tag: str) -> str: ...
    async def order(self, order_id: str) -> OrderState: ...
    async def cancel(self, order_id: str) -> None: ...
    async def day_pnl(self) -> Optional[float]: ...
    async def history(self, token: int, days: int = 5) -> list[dict]: ...


def opposite(side: str) -> str:
    return "SELL" if side == "BUY" else "BUY"


class LiveBroker(Broker):
    """Real orders on Zerodha through Kite Connect. MIS (intraday) on NSE only."""
    live = True
    _instrument_cache: dict = {}   # (api_key, date) -> {tradingsymbol: row}

    def __init__(self, kite):
        self.kite = kite

    async def _call(self, fn, *args, **kwargs):
        return await asyncio.to_thread(fn, *args, **kwargs)

    async def instruments(self, symbols):
        key = (getattr(self.kite, "api_key", ""), date.today())
        rows = self._instrument_cache.get(key)
        if rows is None:
            # One download per day, not one per analysis.
            nse = await self._call(self.kite.instruments, "NSE")
            rows = {r["tradingsymbol"]: r for r in nse}
            self._instrument_cache.clear()
            self._instrument_cache[key] = rows
        out = {}
        for s in symbols:
            r = rows.get(s)
            if r:
                out[s] = Instrument(s, int(r["instrument_token"]),
                                    tradable=r.get("segment") != "INDICES" and r.get("instrument_type") == "EQ")
        return out

    async def place_entry(self, symbol, side, qty, price, tag):
        k = self.kite
        return str(await self._call(
            k.place_order, variety=k.VARIETY_REGULAR, exchange=k.EXCHANGE_NSE, tradingsymbol=symbol,
            transaction_type=side, quantity=int(qty), product=k.PRODUCT_MIS,
            order_type=k.ORDER_TYPE_LIMIT, price=round(price, 2), tag=tag))

    async def place_stop(self, symbol, side, qty, trigger, tag):
        k = self.kite
        return str(await self._call(
            k.place_order, variety=k.VARIETY_REGULAR, exchange=k.EXCHANGE_NSE, tradingsymbol=symbol,
            transaction_type=side, quantity=int(qty), product=k.PRODUCT_MIS,
            order_type=k.ORDER_TYPE_SLM, trigger_price=round(trigger, 2), tag=tag))

    async def exit_market(self, symbol, side, qty, tag):
        k = self.kite
        return str(await self._call(
            k.place_order, variety=k.VARIETY_REGULAR, exchange=k.EXCHANGE_NSE, tradingsymbol=symbol,
            transaction_type=side, quantity=int(qty), product=k.PRODUCT_MIS,
            order_type=k.ORDER_TYPE_MARKET, tag=tag))

    async def order(self, order_id):
        hist = await self._call(self.kite.order_history, order_id)
        if not hist:
            return OrderState("UNKNOWN")
        last = hist[-1]
        return OrderState(last.get("status", "UNKNOWN"), int(last.get("filled_quantity") or 0),
                          float(last.get("average_price") or 0.0), last.get("status_message") or "")

    async def cancel(self, order_id):
        await self._call(self.kite.cancel_order, variety=self.kite.VARIETY_REGULAR, order_id=order_id)

    async def day_pnl(self):
        pos = await self._call(self.kite.positions)
        return round(sum(float(p.get("m2m") or p.get("pnl") or 0) for p in pos.get("day", [])), 2)

    async def history(self, token, days=5):
        to = datetime.now()
        rows = await self._call(self.kite.historical_data, token, to - timedelta(days=days), to, "5minute")
        return [{"time": c["date"].isoformat() if hasattr(c["date"], "isoformat") else str(c["date"]),
                 "open": c["open"], "high": c["high"], "low": c["low"],
                 "close": c["close"], "volume": c["volume"]} for c in rows[-200:]]


class PaperBroker(Broker):
    """Simulated orders. Entries fill at once at the limit price; stops and exits are
    settled by the worker against live prices. Prices and instruments still come from
    the real feed when one is given (data_source)."""
    live = False

    def __init__(self, data_source: Optional[LiveBroker] = None):
        self.data = data_source
        self._ids = itertools.count(1)
        self.orders: dict[str, OrderState] = {}

    def _new(self, state: OrderState) -> str:
        oid = f"paper-{next(self._ids)}"
        self.orders[oid] = state
        return oid

    async def instruments(self, symbols):
        return await self.data.instruments(symbols) if self.data else {}

    async def place_entry(self, symbol, side, qty, price, tag):
        return self._new(OrderState("COMPLETE", qty, price))

    async def place_stop(self, symbol, side, qty, trigger, tag):
        return self._new(OrderState("TRIGGER PENDING", 0, 0.0))

    async def exit_market(self, symbol, side, qty, tag):
        return self._new(OrderState("COMPLETE", qty, 0.0))

    async def order(self, order_id):
        return self.orders.get(order_id, OrderState("UNKNOWN"))

    async def cancel(self, order_id):
        if order_id in self.orders and self.orders[order_id].status not in DONE:
            self.orders[order_id].status = "CANCELLED"

    async def day_pnl(self):
        return None   # the worker's own book is the truth in paper mode

    async def history(self, token, days=5):
        return await self.data.history(token, days) if self.data else []
