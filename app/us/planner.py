"""Turns target weights into whole-share orders. Pure functions: the runner and the tests share them."""

import math

from app.us.strategy import needs_trade
from app.us.universe import CASH


def target_map(weights, assets, park_cash: bool, cash_buffer_pct: float) -> dict[str, float]:
    out = {a.symbol: float(w) for a, w in zip(assets, weights)}
    if park_cash:
        out[CASH.symbol] = max(0.0, 1.0 - sum(out.values()) - cash_buffer_pct / 100)
    return out


def make_orders(targets: dict[str, float], *, nav: float, held: dict[str, int], prices: dict[str, float],
                band: float, full_rebalance: bool) -> tuple[list[dict], list[dict]]:
    """
    Returns (orders, rows). rows explain every symbol: current and target weight and what happens.
    Holdings outside the targets (bought by hand) are left alone and listed as such.
    On a day that is not a full rebalance only exits go through, as in the backtest.
    """
    orders, rows = [], []
    for sym in sorted(set(targets) | set(held)):
        qty = int(held.get(sym, 0))
        px = prices.get(sym)
        row = {"symbol": sym, "held": qty, "price": px, "target_pct": round(100 * targets.get(sym, 0.0), 2)}
        if sym not in targets:
            row.update(action="left alone", why="not part of the plan (held outside the app's list)")
            rows.append(row)
            continue
        if not px or px <= 0:
            row.update(action="none", why="no price")
            rows.append(row)
            continue
        cur = qty * px / nav if nav > 0 else 0.0
        tgt = targets[sym]
        row["current_pct"] = round(100 * cur, 2)
        if not needs_trade(cur, tgt, band):
            row.update(action="hold", why=f"within the {100 * band:.0f}% band")
        elif not full_rebalance and not (tgt == 0 and qty > 0):
            row.update(action="hold", why="not a rebalance day (only exits trade between rebalances)")
        else:
            want = int(math.floor(tgt * nav / px))
            delta = want - qty
            if delta == 0:
                row.update(action="hold", why="less than one share away")
            else:
                side = "BUY" if delta > 0 else "SELL"
                orders.append({"symbol": sym, "side": side, "qty": abs(delta)})
                row.update(action=f"{side} {abs(delta)}", why="exit: trend broken" if tgt == 0 else "rebalance to target")
        rows.append(row)
    orders.sort(key=lambda o: o["side"] != "SELL")      # sells first
    return orders, rows
