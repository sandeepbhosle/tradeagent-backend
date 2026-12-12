"""Saves signals and trades so history survives restarts."""

import logging

from app.models.database import Signal, Trade, session_factory, utcnow

logger = logging.getLogger("tradeagent.store")

SIGNAL_FIELDS = {"symbol", "action", "entry", "target", "sl", "qty", "confidence", "reasoning", "status", "status_note", "executed"}
TRADE_FIELDS = {"signal_id", "mode", "symbol", "side", "qty", "entry_price", "sl", "target", "exit_price",
                "exit_reason", "pnl", "charges", "entry_order_id", "sl_order_id", "status", "closed_at"}


class Store:
    def __init__(self, user_id: str):
        self.user_id = user_id

    async def add_signal(self, data: dict) -> str:
        async with session_factory()() as s:
            row = Signal(user_id=self.user_id, **{k: v for k, v in data.items() if k in SIGNAL_FIELDS})
            s.add(row)
            await s.commit()
            return row.id

    async def update_signal(self, signal_id: str, **changes) -> None:
        async with session_factory()() as s:
            row = await s.get(Signal, signal_id)
            if row and row.user_id == self.user_id:
                for k, v in changes.items():
                    if k in SIGNAL_FIELDS:
                        setattr(row, k, v)
                await s.commit()

    async def add_trade(self, data: dict) -> str:
        async with session_factory()() as s:
            row = Trade(user_id=self.user_id, **{k: v for k, v in data.items() if k in TRADE_FIELDS})
            s.add(row)
            await s.commit()
            return row.id

    async def update_trade(self, trade_id: str, **changes) -> None:
        async with session_factory()() as s:
            row = await s.get(Trade, trade_id)
            if row and row.user_id == self.user_id:
                for k, v in changes.items():
                    if k in TRADE_FIELDS:
                        setattr(row, k, v)
                if changes.get("status") == "closed" and not row.closed_at:
                    row.closed_at = utcnow()
                await s.commit()
