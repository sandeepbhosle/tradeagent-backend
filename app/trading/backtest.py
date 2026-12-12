"""
Backtest the fixed-rule strategy on 5-minute candles, with the same limits as the agent.

Deliberately cautious, so results are not flattered:
- A signal on a closed candle is entered at the NEXT candle's open, plus slippage.
- If a candle touches both the stop-loss and the target, the stop is assumed to come first.
- A gap through the stop fills at the candle's open (worse than the stop).
- Charges (estimated Zerodha intraday) and slippage are taken off every trade.
- Square-off at the square-off time, at that candle's open. A day's last candle closes
  anything left (missing data).
- Daily loss limit and max open positions apply across all symbols together.
"""

from dataclasses import asdict, dataclass, field
from datetime import datetime, time, timedelta
from typing import Optional

from app.trading import charges as charges_mod
from app.trading.rules import NO_ENTRY_AFTER, entry_window, parse_hhmm, position_size, to_ist, trade_pnl
from app.trading.strategy import StrategyParams, evaluate

CANDLE = timedelta(minutes=5)
LOOKBACK = 150          # closed candles handed to the strategy (today + part of yesterday)


@dataclass
class BacktestConfig:
    capital: float = 25000.0
    risk_per_trade_pct: float = 1.0
    max_capital: float = 25000.0
    max_daily_loss: float = 2500.0
    max_positions: int = 2
    last_entry_time: str = "15:00"
    squareoff_time: str = "15:10"
    slippage_pct: float = 0.02          # paid on entry and on exit
    split: float = 0.7                  # first 70% of days vs the last 30%
    params: StrategyParams = field(default_factory=StrategyParams)

    @classmethod
    def from_settings(cls, s: dict, params: dict | None = None) -> "BacktestConfig":
        keys = {"capital", "risk_per_trade_pct", "max_capital", "max_daily_loss", "max_positions",
                "last_entry_time", "squareoff_time", "slippage_pct"}
        return cls(**{k: v for k, v in s.items() if k in keys}, params=StrategyParams.from_dict(params))


@dataclass
class _Open:
    symbol: str
    side: str
    qty: int
    entry: float
    sl: float
    target: float
    opened: datetime
    reason: str


def _parse(c: dict) -> dict:
    t = c["time"]
    dt = t if isinstance(t, datetime) else datetime.fromisoformat(str(t))
    return {**c, "time": to_ist(dt), "open": float(c["open"]), "high": float(c["high"]),
            "low": float(c["low"]), "close": float(c["close"]), "volume": int(float(c["volume"]))}


def run(candles_by_symbol: dict[str, list[dict]], cfg: Optional[BacktestConfig] = None,
        entry_days: Optional[set[str]] = None) -> dict:
    """entry_days: only open trades on these days (ISO dates). The other days still warm up
    the indicators. Used by the walk-forward test."""
    cfg = cfg or BacktestConfig()
    last_entry = parse_hhmm(cfg.last_entry_time, NO_ENTRY_AFTER)
    squareoff = parse_hhmm(cfg.squareoff_time, time(15, 10))
    slip = cfg.slippage_pct / 100

    data = {s: sorted((_parse(c) for c in cs), key=lambda c: c["time"]) for s, cs in candles_by_symbol.items() if cs}
    timeline = sorted({c["time"] for cs in data.values() for c in cs})
    index = {s: {c["time"]: i for i, c in enumerate(cs)} for s, cs in data.items()}

    open_pos: dict[str, _Open] = {}
    pending: dict[str, dict] = {}            # symbol -> signal waiting for the next open
    trades: list[dict] = []
    day_net: dict[str, float] = {}
    deployed = {"now": 0.0, "max": 0.0}

    def close(pos: _Open, price: float, when: datetime, reason: str):
        fill = price * (1 - slip) if pos.side == "BUY" else price * (1 + slip)
        gross = trade_pnl(pos.side, pos.qty, pos.entry, fill)
        cost = charges_mod.for_trade(pos.side, pos.qty, pos.entry, fill)
        day = when.date().isoformat()
        day_net[day] = day_net.get(day, 0.0) + gross - cost
        trades.append({"symbol": pos.symbol, "side": pos.side, "qty": pos.qty,
                       "entry_time": pos.opened.isoformat(), "entry": round(pos.entry, 2),
                       "sl": round(pos.sl, 2), "target": round(pos.target, 2),
                       "exit_time": when.isoformat(), "exit": round(fill, 2), "exit_reason": reason,
                       "gross_pnl": round(gross, 2), "charges": cost, "net_pnl": round(gross - cost, 2),
                       "signal": pos.reason})
        deployed["now"] -= pos.qty * pos.entry
        del open_pos[pos.symbol]

    for ts in timeline:
        day = ts.date().isoformat()
        for sym, cs in data.items():
            i = index[sym].get(ts)
            if i is None:
                continue
            c = cs[i]

            # 1. Fill a signal from the previous candle at this open.
            sig = pending.pop(sym, None)
            if sig and sig["day"] == day and sym not in open_pos and len(open_pos) < cfg.max_positions \
                    and -day_net.get(day, 0.0) < cfg.max_daily_loss and entry_window(ts, last_entry)[0]:
                fill = c["open"] * (1 + slip) if sig["action"] == "BUY" else c["open"] * (1 - slip)
                dist = sig["stop_dist"]
                sl = fill - dist if sig["action"] == "BUY" else fill + dist
                target = fill + cfg.params.reward_risk * dist if sig["action"] == "BUY" else fill - cfg.params.reward_risk * dist
                qty = position_size(fill, sl, cfg.capital, cfg.risk_per_trade_pct, cfg.max_capital)
                if qty > 0:
                    open_pos[sym] = _Open(sym, sig["action"], qty, fill, sl, target, ts, sig["reasoning"])
                    deployed["now"] += qty * fill
                    deployed["max"] = max(deployed["max"], deployed["now"])

            # 2. Exits during this candle.
            pos = open_pos.get(sym)
            if pos:
                if ts.time() >= squareoff:
                    close(pos, c["open"], ts, "squareoff")
                else:
                    long = pos.side == "BUY"
                    stop_hit = c["low"] <= pos.sl if long else c["high"] >= pos.sl
                    target_hit = c["high"] >= pos.target if long else c["low"] <= pos.target
                    if stop_hit:
                        gapped = c["open"] <= pos.sl if long else c["open"] >= pos.sl
                        close(pos, c["open"] if gapped else pos.sl, ts, "stoploss")
                    elif target_hit:
                        gapped = c["open"] >= pos.target if long else c["open"] <= pos.target
                        close(pos, c["open"] if gapped else pos.target, ts, "target")
                    elif i + 1 >= len(cs) or cs[i + 1]["time"].date() != ts.date():
                        close(pos, c["close"], ts, "end_of_data")   # the day's last candle in the data

            # 3. After this candle closes: look for a new signal for the next open.
            if sym in open_pos or -day_net.get(day, 0.0) >= cfg.max_daily_loss:
                continue
            nxt = ts + CANDLE
            if not entry_window(nxt, last_entry)[0] or (entry_days is not None and day not in entry_days):
                continue
            res = evaluate(cs[max(0, i + 1 - LOOKBACK): i + 1], cfg.params)
            if res["action"] in ("BUY", "SELL"):
                pending[sym] = {"action": res["action"], "day": day, "reasoning": res["reasoning"],
                                "stop_dist": abs(res["entry"] - res["sl"])}

    return {"config": {**asdict(cfg), "params": cfg.params.to_dict()},
            "symbols": sorted(data), "first_day": timeline[0].date().isoformat() if timeline else None,
            "last_day": timeline[-1].date().isoformat() if timeline else None,
            "trading_days": sorted({t.date().isoformat() for t in timeline}),
            "max_deployed": round(deployed["max"], 2),
            "summary": summarise(trades, cfg.capital),
            "split": split_summary(trades, day_net, cfg),
            "by_symbol": {s: summarise([t for t in trades if t["symbol"] == s], cfg.capital) for s in sorted(data)},
            "daily": [{"day": d, "net_pnl": round(v, 2)} for d, v in sorted(day_net.items())],
            "trades": trades}


def summarise(trades: list[dict], capital: float) -> dict:
    nets = [t["net_pnl"] for t in trades]
    wins = [n for n in nets if n > 0]
    losses = [n for n in nets if n <= 0]
    equity = peak = max_dd = 0.0
    for n in nets:
        equity += n
        peak = max(peak, equity)
        max_dd = max(max_dd, peak - equity)
    reasons: dict[str, int] = {}
    for t in trades:
        reasons[t["exit_reason"]] = reasons.get(t["exit_reason"], 0) + 1
    total_loss = -sum(losses)
    return {
        "trades": len(nets),
        "wins": len(wins),
        "losses": len(losses),
        "win_rate_pct": round(100 * len(wins) / len(nets), 1) if nets else 0.0,
        "gross_pnl": round(sum(t["gross_pnl"] for t in trades), 2),
        "charges": round(sum(t["charges"] for t in trades), 2),
        "net_pnl": round(sum(nets), 2),
        "return_pct": round(100 * sum(nets) / capital, 2) if capital else 0.0,
        "avg_win": round(sum(wins) / len(wins), 2) if wins else 0.0,
        "avg_loss": round(sum(losses) / len(losses), 2) if losses else 0.0,
        "expectancy": round(sum(nets) / len(nets), 2) if nets else 0.0,
        "profit_factor": round(sum(wins) / total_loss, 2) if total_loss > 0 else None,
        "max_drawdown": round(max_dd, 2),
        "max_drawdown_pct": round(100 * max_dd / capital, 2) if capital else 0.0,
        "exits": reasons,
    }


def split_summary(trades: list[dict], day_net: dict, cfg: BacktestConfig) -> dict:
    """The same numbers for the earlier and later part of the period. A real edge should show in both."""
    days = sorted({t["exit_time"][:10] for t in trades})
    if len(days) < 5:
        return {"note": "Too few trading days to split"}
    cut = days[int(len(days) * cfg.split)]
    first = [t for t in trades if t["exit_time"][:10] < cut]
    last = [t for t in trades if t["exit_time"][:10] >= cut]
    return {"cut_day": cut, "first": summarise(first, cfg.capital), "last": summarise(last, cfg.capital)}
