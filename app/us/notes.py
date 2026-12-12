"""US portfolio notes for the dashboard and the Obsidian export (amounts in US dollars)."""

import json

from sqlalchemy import select

from app.models.database import Backtest, Remittance, UsNav, UsOrder, UsPlan, session_factory
from app.us.runner import UsRunner, load_settings, plan_dict

LRS_LIMIT_USD = 250_000


def usd(x) -> str:
    if x is None:
        return "—"
    x = float(x)
    return f"-${abs(x):,.2f}" if x < 0 else f"${x:,.2f}"


async def build_us(user_id: str, link, note, when) -> tuple[list[dict], dict]:
    """Returns (notes, home_props). `link`, `note`, `when` are the vault helpers."""
    settings = await load_settings(user_id)
    await UsRunner(user_id, settings).expire_stale()
    async with session_factory()() as s:
        plans = (await s.execute(select(UsPlan).where(UsPlan.user_id == user_id)
                                 .order_by(UsPlan.created_at.desc()).limit(60))).scalars().all()
        navs = (await s.execute(select(UsNav).where(UsNav.user_id == user_id).order_by(UsNav.date.desc())
                                .limit(30))).scalars().all()
        orders = (await s.execute(select(UsOrder).where(UsOrder.user_id == user_id)
                                  .order_by(UsOrder.placed_at.desc()).limit(300))).scalars().all()
        backtests = [b for b in (await s.execute(select(Backtest).where(Backtest.user_id == user_id)
                                                 .order_by(Backtest.created_at.desc()).limit(50))).scalars().all()
                     if json.loads(b.request_json or "{}").get("market") == "US"]
        rems = (await s.execute(select(Remittance).where(Remittance.user_id == user_id)
                                .order_by(Remittance.date))).scalars().all()
    if not (settings["us_enabled"] or plans or navs or backtests or rems):
        return [], {}

    notes = []
    by_plan: dict[str, list] = {}
    for o in orders:
        by_plan.setdefault(o.plan_id, []).append(o)

    waiting = None
    for p in plans:
        d = plan_dict(p)
        if p.status == "awaiting_approval" and waiting is None:
            waiting = p.id
        sections = [{"heading": "Decision", "kind": "us_plan", "id": p.id, "status": p.status, "note": p.note or "",
                     "session_date": p.session_date, "mode": p.mode}]
        if d.get("orders"):
            sections.append({"heading": "Orders (market-on-close)", "kind": "table", "columns": ["ETF", "Side", "Shares", "Price at plan", "About"],
                             "rows": [[o["symbol"], o["side"], o["qty"], usd(d["prices"].get(o["symbol"])),
                                       usd(o["qty"] * (d["prices"].get(o["symbol"]) or 0))] for o in d["orders"]]})
        if d.get("refused"):
            sections.append({"heading": "Stopped by the LRS checks", "kind": "table", "columns": ["ETF", "Side", "Shares", "Why"],
                             "rows": [[o.get("symbol"), o.get("side"), o.get("qty"), o.get("reason")] for o in d["refused"]]})
        if d.get("rows"):
            sections.append({"heading": "Every ETF", "kind": "table",
                             "columns": ["ETF", "Held", "Now %", "Target %", "Action", "Why"],
                             "rows": [[r["symbol"], r["held"], r.get("current_pct", "—"), r["target_pct"], r["action"], r["why"]]
                                      for r in d["rows"]]})
        if d.get("reasons"):
            sections.append({"heading": "Trend and risk", "kind": "table", "columns": ["ETF", "In", "Close", "Average", "Momentum %", "Volatility %", "Why"],
                             "rows": [[r["symbol"], "yes" if r.get("in") else "no", r.get("close", "—"), r.get("sma", "—"),
                                       r.get("momentum_pct", "—"), r.get("vol_pct", "—"), r.get("why", "")] for r in d["reasons"]]})
        sent = by_plan.get(p.id, [])
        if sent:
            sections.append({"heading": "Sent to IBKR", "kind": "table", "columns": ["ETF", "Side", "Shares", "Status", "Filled", "Avg price", "Commission"],
                             "rows": [[o.symbol, o.side, o.qty, o.status, o.filled, usd(o.avg_price), usd(o.commission)] for o in sent]})
        notes.append(note(f"us-plan/{p.id}", "us_plan", "US plans", f"US plan for {p.session_date} · {p.status.replace('_', ' ')}",
                          {"Status": p.status.replace("_", " "), "Mode": p.mode, "Account": p.account or "",
                           "Signal from close of": p.bar_date, "Orders go into close of": p.session_date,
                           "Full rebalance": "yes" if p.full_rebalance else "no (exits only)",
                           "Account value": usd(p.nav), "Cash": usd(p.cash), "Made": when(p.created_at),
                           "Note": p.note or ""}, sections))

    for b in backtests:
        res = json.loads(b.result_json)
        sm, bm = res.get("summary", {}), res.get("benchmark") or {}
        wf, mc = res.get("walk_forward") or {}, res.get("monte_carlo") or {}
        verdict = "PASSED" if b.passed else "FAILED"
        sections = [{"heading": "Verdict", "kind": "table", "columns": ["Check", "Result", "Value", "Needs"],
                     "rows": [[c["check"], "pass" if c["passed"] else "FAIL", str(c["value"]), c["required"]]
                              for c in (res.get("validation") or {}).get("checks", [])]},
                    {"heading": "Strategy against holding SPY", "kind": "table", "columns": ["", "This strategy", "SPY held"],
                     "rows": [[k, f"{sm.get(f)}{u}", f"{bm.get(f)}{u}" if bm else "—"] for k, f, u in (
                         ("Yearly return (CAGR)", "cagr_pct", "%"), ("Volatility", "volatility_pct", "%"), ("Sharpe", "sharpe", ""),
                         ("Worst fall (max drawdown)", "max_drawdown_pct", "%"), ("Total return", "total_return_pct", "%"))]},
                    {"heading": "Costs and trading", "kind": "props", "props": {
                        "Trades": sm.get("trades"), "Costs": usd(sm.get("costs")), "Costs a year": f"{sm.get('costs_pct_per_year')}% of the portfolio",
                        "Turnover a year": f"{sm.get('turnover_per_year')}x", "Average invested": f"{sm.get('avg_invested_pct')}%"}},
                    {"heading": "Year by year", "kind": "table", "columns": ["Year", "Return"],
                     "rows": [[y["year"], f"{y['return_pct']}%"] for y in res.get("yearly", [])]}]
        if wf.get("folds"):
            sections.append({"heading": "Walk-forward (chosen on the earlier years, tested on the next)", "kind": "table",
                             "columns": ["Tested on", "Chosen", "Test CAGR", "Test Sharpe"],
                             "rows": [[" to ".join(f["test_period"]), json.dumps(f.get("chosen")),
                                       f"{f['test_stats'].get('cagr_pct', '—')}%", f["test_stats"].get("sharpe", "—")]
                                      for f in wf["folds"]]})
        if mc.get("runs"):
            sections.append({"heading": "Monte Carlo (5-year paths from shuffled months)", "kind": "props", "props": {
                "Chance of losing money": f"{mc['loss_probability_pct']}%", "Yearly return, 5th percentile": f"{mc['cagr_p5_pct']}%",
                "Yearly return, median": f"{mc['cagr_median_pct']}%", "Yearly return, 95th percentile": f"{mc['cagr_p95_pct']}%",
                "Worst fall, 95th percentile": f"{mc['max_drawdown_p95_pct']}%"}})
        sections.append({"heading": "Read this", "kind": "text", "text": (res.get("validation") or {}).get("note", "")})
        notes.append(note(f"us-backtest/{b.id}", "us_backtest", "US backtests",
                          f"US backtest {res.get('first_day')} to {res.get('last_day')} · {verdict}",
                          {"Verdict": verdict, "ETFs": ", ".join(res.get("symbols", [])), "Settings id": b.params_hash,
                           "Data": res.get("data_source", ""), "Run": when(b.created_at)}, sections))

    years: dict[str, dict] = {}
    for r in rems:
        y = years.setdefault(r.fy, {"usd": 0.0, "inr": 0.0, "n": 0})
        y["usd"] += r.amount_usd or 0
        y["inr"] += r.amount_inr or 0
        y["n"] += 1
    notes.append(note("remittances", "remittances", "", "Remittances (LRS)", {"Limit": "USD 250,000 per financial year (April-March)"},
                      [{"heading": "By financial year", "kind": "table", "columns": ["Year", "Sent (USD)", "Sent (INR)", "Left (USD)", "Used"],
                        "rows": [[fy, usd(y["usd"]), f"₹{y['inr']:,.0f}", usd(LRS_LIMIT_USD - y["usd"]),
                                  f"{100 * y['usd'] / LRS_LIMIT_USD:.1f}%"] for fy, y in sorted(years.items())]},
                       {"heading": "Entries", "kind": "table", "columns": ["Date", "Year", "USD", "INR", "Bank", "Note"],
                        "rows": [[r.date, r.fy, usd(r.amount_usd), f"₹{(r.amount_inr or 0):,.0f}", r.bank or "", r.note or ""]
                                 for r in reversed(rems)]},
                       {"heading": "Read this", "kind": "text",
                        "text": "Type each remittance from your bank's advice. The limit counts every bank together. "
                                "Banks collect TCS above a yearly threshold; check the current rate and how to claim it "
                                "with your bank or tax adviser."}]))

    last = navs[0] if navs else None
    positions = json.loads(last.positions_json or "{}") if last else {}
    us = note("us", "us", "", "US portfolio",
              {"Switched on": "yes" if settings["us_enabled"] else "no", "Mode": settings["mode"],
               "Approval": "you approve each plan" if settings["approval"] == "always" else "automatic",
               "Account": last.account if last else "", "Account value": usd(last.nav) if last else "—",
               "Cash": usd(last.cash) if last else "—", "As of close": last.date if last else "—",
               "Waiting for you": link(f"us-plan/{waiting}", "plan") if waiting else "nothing",
               "Remittances": link("remittances", "LRS ledger")},
              [{"heading": "Holdings", "kind": "table", "columns": ["ETF", "Shares", "Average cost"],
                "rows": [[k, v["qty"], usd(v["avg_cost"])] for k, v in sorted(positions.items()) if v.get("qty")]},
               {"heading": "Plans", "kind": "table", "columns": ["Orders go in", "Status", "Orders", "Plan"],
                "rows": [[p.session_date, p.status.replace("_", " "), len(json.loads(p.plan_json or "{}").get("orders", [])),
                          link(f"us-plan/{p.id}", "open")] for p in plans[:20]]},
               {"heading": "Account value by close", "kind": "table", "columns": ["Close", "Value", "Cash"],
                "rows": [[n.date, usd(n.nav), usd(n.cash)] for n in navs]},
               {"heading": "Backtests", "kind": "list",
                "items": [link(f"us-backtest/{b.id}", f"{when(b.created_at)} · {'PASSED' if b.passed else 'FAILED'}") for b in backtests]},
               {"heading": "How it works", "kind": "text",
                "text": "Long-only ETFs, no borrowing. After each US close the plan for the next close is made from that "
                        "day's prices; orders go in as market-on-close about 20 minutes before the next close, only if "
                        "the plan was approved and the kill switch is off. Amounts in US dollars."}])
    notes.append(us)
    home_props = {"US portfolio": link("us", f"{settings['mode']} · {usd(last.nav) if last else 'no value yet'}")}
    if waiting:
        home_props["US plan waiting"] = link(f"us-plan/{waiting}", "approve or reject")
    return notes, home_props
