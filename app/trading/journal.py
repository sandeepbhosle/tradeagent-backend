"""
The paper-trading journal: daily results from the saved trades, after estimated
charges, in the same shape as the backtest so the two can be compared.
"""

from datetime import date, datetime, timedelta, timezone

from sqlalchemy import select

from app.models.database import Trade, session_factory
from app.trading.backtest import summarise
from app.trading.rules import to_ist


def _as_backtest_trade(t: Trade) -> dict:
    closed = to_ist(t.closed_at.replace(tzinfo=timezone.utc)) if t.closed_at else None
    gross = float(t.pnl or 0.0)
    cost = float(t.charges or 0.0)
    return {"symbol": t.symbol, "side": t.side, "qty": t.qty, "entry": t.entry_price, "exit": t.exit_price,
            "exit_reason": t.exit_reason or "", "exit_time": closed.isoformat() if closed else "",
            "gross_pnl": round(gross, 2), "charges": round(cost, 2), "net_pnl": round(gross - cost, 2), "mode": t.mode}


async def closed_trades(user_id: str, since: date, mode: str | None = None) -> list[dict]:
    start = datetime.combine(since, datetime.min.time()) - timedelta(hours=6)   # IST day starts 5:30 before UTC
    async with session_factory()() as s:
        q = select(Trade).where(Trade.user_id == user_id, Trade.status == "closed", Trade.closed_at >= start)
        if mode:
            q = q.where(Trade.mode == mode)
        rows = (await s.execute(q.order_by(Trade.closed_at))).scalars().all()
    return [t for t in (_as_backtest_trade(r) for r in rows) if t["exit_time"][:10] >= since.isoformat()]


async def journal(user_id: str, days: int = 30, mode: str | None = "paper", capital: float = 25000.0,
                  today: date | None = None) -> dict:
    today = today or to_ist(datetime.now(timezone.utc)).date()
    since = today - timedelta(days=days - 1)
    trades = await closed_trades(user_id, since, mode)
    by_day: dict[str, list[dict]] = {}
    for t in trades:
        by_day.setdefault(t["exit_time"][:10], []).append(t)
    daily, equity, peak = [], 0.0, 0.0
    for day in sorted(by_day):
        s = summarise(by_day[day], capital)
        equity += s["net_pnl"]
        peak = max(peak, equity)
        daily.append({"day": day, "trades": s["trades"], "wins": s["wins"], "win_rate_pct": s["win_rate_pct"],
                      "gross_pnl": s["gross_pnl"], "charges": s["charges"], "net_pnl": s["net_pnl"],
                      "cumulative": round(equity, 2), "drawdown": round(peak - equity, 2)})
    return {"from": since.isoformat(), "to": today.isoformat(), "mode": mode or "all",
            "summary": summarise(trades, capital), "daily": daily,
            "note": "Charges are estimates. Paper fills are simulated at the signal price."}


async def day_summary(user_id: str, day: date) -> dict:
    trades = await closed_trades(user_id, day)
    trades = [t for t in trades if t["exit_time"][:10] == day.isoformat()]
    return {"day": day.isoformat(), **summarise(trades, 25000.0)}
