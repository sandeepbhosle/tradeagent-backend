"""
LRS guardrails for the US account, checked on every plan and again right before placing.

Under India's Liberalised Remittance Scheme the money is your own and the account must stay a
plain cash account: no borrowing, no short selling, no derivatives. So:
  - Only whitelisted ETFs (the universe plus the T-bill ETF), stock type only.
  - No selling more than you hold (no shorts).
  - Buys never cost more than the cash on hand plus this batch's sale proceeds, less a buffer.
    If they would, buys are cut down, largest first; they are never funded by margin.
  - Holdings after the batch never exceed what you own (gross <= NAV).
  - One buy may not exceed `max_order_pct` of NAV, and a day's batch at most `max_orders`.
  - The account must match the mode: IBKR paper accounts start with "DU"; live ones do not.
"""

from dataclasses import dataclass

from app.us import costs


@dataclass
class GuardConfig:
    cash_buffer_pct: float = 1.0       # keep 1% of NAV in cash
    max_order_pct: float = 35.0
    max_orders: int = 30
    sell_proceeds_haircut: float = 0.98   # sale prices at the close can differ from the plan's


def check_account(mode: str, account: str) -> str | None:
    """Returns the reason to refuse, or None."""
    if not account:
        return "No IBKR account id was reported by the gateway."
    paper = account.upper().startswith("DU")
    if mode == "paper" and not paper:
        return f"Mode is paper but {account} is a live account. Log the gateway in to your paper account."
    if mode == "live" and paper:
        return f"Mode is live but {account} is a paper account."
    if mode not in ("paper", "live"):
        return f"Unknown mode {mode!r}."
    return None


def check_orders(orders: list[dict], *, nav: float, cash: float, held: dict[str, int], prices: dict[str, float],
                 whitelist: set[str], cfg: GuardConfig | None = None) -> tuple[list[dict], list[dict]]:
    """
    orders: [{"symbol", "side": "BUY"/"SELL", "qty"}]. Returns (allowed, refused) where refused
    items carry a "reason". Allowed BUY quantities may be smaller than asked (with a "note").
    """
    cfg = cfg or GuardConfig()
    allowed, refused = [], []
    if nav <= 0:
        return [], [{**o, "reason": "NAV is zero or unknown"} for o in orders]
    if len(orders) > cfg.max_orders:
        return [], [{**o, "reason": f"more than {cfg.max_orders} orders in one day; check the plan"} for o in orders]
    sells, buys = [], []
    for o in orders:
        sym, side, qty = str(o.get("symbol", "")).upper(), o.get("side"), int(o.get("qty") or 0)
        px = prices.get(sym)
        if sym not in whitelist:
            refused.append({**o, "reason": f"{sym} is not on the allowed list"})
        elif side not in ("BUY", "SELL") or qty <= 0:
            refused.append({**o, "reason": "bad side or quantity"})
        elif not px or px <= 0:
            refused.append({**o, "reason": "no price"})
        elif side == "BUY" and qty * px > nav * cfg.max_order_pct / 100:      # sales are capped by what is held
            refused.append({**o, "reason": f"order worth ${qty * px:,.0f} is over {cfg.max_order_pct}% of NAV"})
        elif side == "SELL" and qty > held.get(sym, 0):
            refused.append({**o, "reason": f"selling {qty} but only {held.get(sym, 0)} held (no short selling)"})
        else:
            (sells if side == "SELL" else buys).append({**o, "symbol": sym, "qty": qty})
    proceeds = sum(o["qty"] * prices[o["symbol"]] * cfg.sell_proceeds_haircut - costs.order_cost("SELL", o["qty"], prices[o["symbol"]])
                   for o in sells)
    budget = cash + proceeds - nav * cfg.cash_buffer_pct / 100
    allowed.extend(sells)
    for o in sorted(buys, key=lambda o: o["qty"] * prices[o["symbol"]]):     # smallest first, so cuts land on the largest
        px = prices[o["symbol"]]
        cost = o["qty"] * px + costs.order_cost("BUY", o["qty"], px)
        if cost <= budget:
            allowed.append(o)
            budget -= cost
            continue
        q = int(max(0.0, budget - costs.COMMISSION_MIN) // px)
        if q > 0:
            allowed.append({**o, "qty": q, "note": f"cut from {o['qty']} to {q} to stay within cash"})
            budget -= q * px + costs.order_cost("BUY", q, px)
        else:
            refused.append({**o, "reason": "not enough cash (no margin under LRS)"})
    after = dict(held)
    for o in allowed:
        after[o["symbol"]] = after.get(o["symbol"], 0) + (o["qty"] if o["side"] == "BUY" else -o["qty"])
    gross = sum(q * prices.get(s, 0) for s, q in after.items() if q > 0)
    if gross > nav * 1.005:
        return [], [{**o, "reason": f"holdings after trading (${gross:,.0f}) would exceed NAV (${nav:,.0f})"} for o in orders]
    return allowed, refused
