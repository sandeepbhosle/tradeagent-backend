"""Saves signals and trades so history survives restarts."""

import logging

from sqlalchemy import select

from app.models.database import Backtest, RiskState, Signal, Trade, session_factory, utcnow
from app.trading import audit as audit_mod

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

    async def audit(self, kind: str, payload: dict) -> None:
        await audit_mod.append(self.user_id, kind, payload)

    async def get_risk_state(self) -> dict | None:
        async with session_factory()() as s:
            row = await s.get(RiskState, self.user_id)
            return {"halted": bool(row.halted), "reason": row.reason or ""} if row else None

    async def set_risk_state(self, halted: bool, reason: str) -> None:
        async with session_factory()() as s:
            row = await s.get(RiskState, self.user_id) or RiskState(user_id=self.user_id)
            row.halted, row.reason, row.updated_at = halted, reason, utcnow()
            s.add(row)
            await s.commit()

    async def closed_nets(self, mode: str) -> list[float]:
        """Net P&L of every closed trade in this mode, oldest first (for the drawdown limit)."""
        async with session_factory()() as s:
            rows = (await s.execute(select(Trade).where(Trade.user_id == self.user_id, Trade.status == "closed",
                                                        Trade.mode == mode).order_by(Trade.closed_at))).scalars().all()
        return [float(r.pnl or 0) - float(r.charges or 0) for r in rows]

    async def validation_passed(self, params_hash: str) -> bool:
        async with session_factory()() as s:
            row = (await s.execute(select(Backtest).where(Backtest.user_id == self.user_id, Backtest.params_hash == params_hash)
                                   .order_by(Backtest.created_at.desc()).limit(1))).scalar_one_or_none()
        return bool(row and row.passed)
