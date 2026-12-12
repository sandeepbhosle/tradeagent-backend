"""
Everything the system knows, as linked notes, so any number can be followed back to its root:
trade -> signal -> stock / day / strategy -> backtests that validated it -> audit events.

A note is plain data:
  {"id": "trade/<id>", "type": "trade", "folder": "Trades", "title": "...",
   "props": {name: value | {"link": id, "text": str}},
   "sections": [{"heading": str, "kind": "text"|"props"|"table"|"list", ...}],
   "links": [ids]}            # outgoing links, filled in by finish()
The dashboard renders these; `to_markdown` turns them into an Obsidian vault.
"""

import json
import re
from datetime import datetime, timedelta, timezone

from sqlalchemy import select

from app.models.database import Backtest, Signal, Trade, UserKeys, session_factory
from app.trading import audit as audit_mod
from app.trading import journal
from app.trading.rules import to_ist
from app.trading.strategy import StrategyParams
from app.trading.validation import params_hash

MAX_ROWS = 500


def link(note_id: str, text: str | None = None) -> dict:
    return {"link": note_id, "text": text or note_id.split("/", 1)[-1]}


def _ist(dt: datetime | None) -> datetime | None:
    return to_ist(dt.replace(tzinfo=timezone.utc)) if dt else None


def _when(dt: datetime | None) -> str:
    d = _ist(dt)
    return d.strftime("%d %b %Y %H:%M") if d else ""


def _money(x) -> str:
    if x is None:
        return ""
    x = float(x)
    return f"-₹{-x:,.2f}" if x < 0 else f"₹{x:,.2f}"


def _note(nid, type_, folder, title, props=None, sections=None) -> dict:
    return {"id": nid, "type": type_, "folder": folder, "title": title, "props": props or {}, "sections": sections or []}


def _collect_links(value, out: list):
    if isinstance(value, dict):
        if "link" in value:
            out.append(value["link"])
        else:
            for v in value.values():
                _collect_links(v, out)
    elif isinstance(value, list):
        for v in value:
            _collect_links(v, out)


def finish(notes: list[dict]) -> list[dict]:
    """Fills `links` and `backlinks`, and drops links to notes that do not exist."""
    ids = {n["id"] for n in notes}
    back: dict[str, list[str]] = {i: [] for i in ids}
    for n in notes:
        found: list[str] = []
        _collect_links(n["props"], found)
        _collect_links(n["sections"], found)
        n["links"] = sorted({i for i in found if i in ids and i != n["id"]})
        for t in n["links"]:
            back[t].append(n["id"])
    for n in notes:
        n["backlinks"] = sorted(set(back[n["id"]]))
    return notes


async def build(user_id: str, agent_status: dict, risk_status: dict) -> list[dict]:
    async with session_factory()() as s:
        keys = await s.get(UserKeys, user_id)
        signals = (await s.execute(select(Signal).where(Signal.user_id == user_id)
                                   .order_by(Signal.created_at.desc()).limit(MAX_ROWS))).scalars().all()
        trades = (await s.execute(select(Trade).where(Trade.user_id == user_id)
                                  .order_by(Trade.opened_at.desc()).limit(MAX_ROWS))).scalars().all()
        backtests = (await s.execute(select(Backtest).where(Backtest.user_id == user_id)
                                     .order_by(Backtest.created_at.desc()).limit(50))).scalars().all()
    settings = json.loads(keys.trade_config_json) if keys and keys.trade_config_json else {}
    events = await audit_mod.events(user_id, 300)
    chain = await audit_mod.verify(user_id)
    jr = await journal.journal(user_id, days=120, mode=None, capital=float(settings.get("capital", 25000)))

    notes: list[dict] = []
    symbols: dict[str, dict] = {}
    days: dict[str, dict] = {}

    def sym_note(sym: str) -> str:
        nid = f"symbol/{sym}"
        if sym not in symbols:
            symbols[sym] = _note(nid, "symbol", "Stocks", sym, {"Exchange": "NSE"},
                                 [{"heading": "Trades", "kind": "list", "items": []},
                                  {"heading": "Signals", "kind": "list", "items": []},
                                  {"heading": "Backtests", "kind": "list", "items": []}])
        return nid

    def day_note(day: str) -> str:
        nid = f"day/{day}"
        if day not in days:
            days[day] = _note(nid, "day", "Days", f"Day {day}", {"Date": day},
                              [{"heading": "Trades", "kind": "list", "items": []},
                               {"heading": "Signals", "kind": "list", "items": []}])
        return nid

    # -------------------------------------------------------------- strategies
    current_hash = params_hash(settings.get("strategy") or {}, settings.get("watchlist") or []) if settings else None
    strategies: dict[str, dict] = {}

    def strategy_note(h: str, params: dict, syms: list[str]) -> str:
        nid = f"strategy/{h}"
        if h not in strategies:
            p = StrategyParams.from_dict(params).to_dict()
            strategies[h] = _note(nid, "strategy", "Strategies", f"Strategy {h}" + (" (current)" if h == current_hash else ""),
                                  {"Id": h, "Current settings": "yes" if h == current_hash else "no",
                                   "Stocks": [link(sym_note(x), x) for x in sorted(syms)], "Validated": "no"},
                                  [{"heading": "Rule", "kind": "text",
                                    "text": "EMA crossover on closed 5-minute candles with the day's VWAP and RSI agreeing; "
                                            "stop at a multiple of ATR, target at reward/risk times the stop."},
                                   {"heading": "Parameters", "kind": "props", "props": p},
                                   {"heading": "Backtests", "kind": "list", "items": []}])
        return nid

    if settings:
        strategy_note(current_hash, settings.get("strategy") or {}, settings.get("watchlist") or [])

    # --------------------------------------------------------------- backtests
    for b in backtests:
        res = json.loads(b.result_json)
        req = json.loads(b.request_json or "{}")
        if req.get("market") == "US":
            continue                                   # shown by the US notes
        h = b.params_hash or res.get("params_hash") or "unknown"
        params = (res.get("config") or {}).get("params", {})
        snid = strategy_note(h, params, res.get("symbols", []))
        if b.passed:
            strategies[h]["props"]["Validated"] = "yes"
        strategies[h]["sections"][2]["items"].append(link(f"backtest/{b.id}", f"{_when(b.created_at)} · {'PASSED' if b.passed else 'FAILED'}"))
        s = res.get("summary", {})
        m = res.get("metrics", {})
        val = res.get("validation") or {}
        mc = res.get("monte_carlo") or {}
        wf = res.get("walk_forward") or {}
        sections = [{"heading": "Verdict", "kind": "table", "columns": ["Check", "Result", "Value", "Needs"],
                     "rows": [[c["check"], "pass" if c["passed"] else "FAIL", str(c["value"]), c["required"]]
                              for c in val.get("checks", [])]},
                    {"heading": "Results", "kind": "props", "props": {
                        "Trades": s.get("trades"), "Win rate": f"{s.get('win_rate_pct')}%",
                        "Net P&L": _money(s.get("net_pnl")), "Charges": _money(s.get("charges")),
                        "Profit factor": s.get("profit_factor"), "Max drawdown": f"{s.get('max_drawdown_pct')}%",
                        "Sharpe": m.get("sharpe"), "Sortino": m.get("sortino"), "CAGR": f"{m.get('cagr_pct')}%",
                        "Cost per trade": _money(m.get("cost_per_trade")), "Turnover": f"{m.get('turnover_x_capital')}x capital"}}]
        if mc.get("runs"):
            sections.append({"heading": "Monte Carlo", "kind": "props", "props": {
                "Chance of a net loss": f"{mc['loss_probability_pct']}%", "Net, 5th percentile": _money(mc["net_p5"]),
                "Net, median": _money(mc["net_median"]), "Net, 95th percentile": _money(mc["net_p95"]),
                "Drawdown, 95th percentile": _money(mc["max_drawdown_p95"])}})
        if wf.get("folds"):
            sections.append({"heading": "Walk-forward", "kind": "table", "columns": ["Trained on", "Tested on", "Chosen", "Test net"],
                             "rows": [[" to ".join(f["train"]), " to ".join(f["test"]), json.dumps(f.get("chosen")),
                                       _money((f.get("test_summary") or {}).get("net_pnl"))] for f in wf["folds"]]})
        sections.append({"heading": "Per stock", "kind": "table", "columns": ["Stock", "Trades", "Net", "Profit factor"],
                         "rows": [[link(sym_note(k), k), v["trades"], _money(v["net_pnl"]), v["profit_factor"]]
                                  for k, v in (res.get("by_symbol") or {}).items()]})
        for k in res.get("symbols", []):
            symbols[k]["sections"][2]["items"].append(link(f"backtest/{b.id}", f"{_when(b.created_at)} · {'PASSED' if b.passed else 'FAILED'}"))
        notes.append(_note(f"backtest/{b.id}", "backtest", "Backtests",
                           f"Backtest {res.get('first_day')} to {res.get('last_day')} · {'PASSED' if b.passed else 'FAILED'}",
                           {"Verdict": "PASSED" if b.passed else "FAILED", "Strategy": link(snid, h),
                            "Stocks": [link(sym_note(x), x) for x in res.get("symbols", [])],
                            "Period": f"{res.get('first_day')} to {res.get('last_day')}", "Run": _when(b.created_at),
                            "Slippage": f"{req.get('slippage_pct', 0.02)}%"}, sections))

    # ----------------------------------------------------------------- signals
    for sg in signals:
        day = _ist(sg.created_at).date().isoformat() if sg.created_at else ""
        nid = f"signal/{sg.id}"
        props = {"Status": sg.status, "Action": sg.action, "Stock": link(sym_note(sg.symbol), sg.symbol),
                 "Day": link(day_note(day), day) if day else "", "Entry": _money(sg.entry), "Stop-loss": _money(sg.sl),
                 "Target": _money(sg.target), "Quantity": sg.qty, "Confidence": sg.confidence, "Time": _when(sg.created_at)}
        if sg.status_note:
            props["Note"] = sg.status_note
        notes.append(_note(nid, "signal", "Signals", f"{sg.action} {sg.symbol} · {_when(sg.created_at)}", props,
                           [{"heading": "Why", "kind": "text", "text": sg.reasoning or ""}]))
        symbols[sg.symbol]["sections"][1]["items"].append(link(nid, f"{sg.action} · {_when(sg.created_at)} · {sg.status}"))
        if day:
            days[day]["sections"][1]["items"].append(link(nid, f"{sg.action} {sg.symbol} · {sg.status}"))

    # ------------------------------------------------------------------ trades
    for t in trades:
        when = t.closed_at or t.opened_at
        day = _ist(when).date().isoformat() if when else ""
        net = None if t.pnl is None else round(float(t.pnl) - float(t.charges or 0), 2)
        nid = f"trade/{t.id}"
        notes.append(_note(nid, "trade", "Trades",
                           f"{t.side} {t.symbol} ×{t.qty} · {_when(t.opened_at)}",
                           {"Status": t.status, "Mode": t.mode, "Stock": link(sym_note(t.symbol), t.symbol),
                            "Signal": link(f"signal/{t.signal_id}", "signal") if t.signal_id else "",
                            "Day": link(day_note(day), day) if day else "", "Side": t.side, "Quantity": t.qty,
                            "Entry": _money(t.entry_price), "Stop-loss": _money(t.sl), "Target": _money(t.target),
                            "Exit": _money(t.exit_price), "Exit reason": t.exit_reason or "", "P&L before charges": _money(t.pnl),
                            "Charges (estimate)": _money(t.charges), "Net P&L": _money(net),
                            "Opened": _when(t.opened_at), "Closed": _when(t.closed_at),
                            "Entry order": t.entry_order_id or "", "Stop order": t.sl_order_id or ""}))
        symbols[t.symbol]["sections"][0]["items"].append(link(nid, f"{t.side} ×{t.qty} · {_money(net) or t.status}"))
        if day:
            days[day]["sections"][0]["items"].append(link(nid, f"{t.side} {t.symbol} · {_money(net) or t.status}"))

    # -------------------------------------------------------------------- days
    for d in jr["daily"]:
        day_note(d["day"])
        days[d["day"]]["props"].update({"Trades": d["trades"], "Wins": d["wins"], "Net P&L": _money(d["net_pnl"]),
                                        "Charges": _money(d["charges"]), "Running total": _money(d["cumulative"]),
                                        "Drawdown": _money(d["drawdown"])})

    # -------------------------------------------------------- live state notes
    st = agent_status or {}
    approvals = [{"id": s.get("id"), "symbol": s.get("symbol"), "action": s.get("action"), "qty": s.get("qty"),
                  "entry": s.get("entry"), "sl": s.get("sl"), "target": s.get("target"), "age": s.get("age_seconds"),
                  "reasoning": s.get("reasoning")} for s in st.get("pending", [])]
    positions = st.get("open_positions", [])
    s_all = jr["summary"]
    home = _note("home", "home", "", "Home", {
        "Agent": "running" if st.get("running") else "stopped", "Mode": st.get("mode", settings.get("trade_mode", "paper")),
        "Approval": st.get("approval_mode", settings.get("approval_mode", "always")),
        "Trading halted": "YES: " + risk_status.get("reason", "") if risk_status.get("halted") else "no",
        "P&L today": _money(st.get("pnl_today", 0)), "Waiting for approval": len(approvals),
        "Open positions": len(positions), "Current strategy": link(f"strategy/{current_hash}", current_hash) if current_hash else "",
        "Watchlist": [link(sym_note(x), x) for x in settings.get("watchlist", [])]},
        [{"heading": "Last 120 days (all trades, after estimated charges)", "kind": "props", "props": {
            "Trades": s_all["trades"], "Win rate": f"{s_all['win_rate_pct']}%", "Net P&L": _money(s_all["net_pnl"]),
            "Charges": _money(s_all["charges"]), "Profit factor": s_all["profit_factor"], "Max drawdown": _money(s_all["max_drawdown"])}},
         {"heading": "Recent days", "kind": "table", "columns": ["Day", "Trades", "Net", "Running total"],
          "rows": [[link(f"day/{d['day']}", d["day"]), d["trades"], _money(d["net_pnl"]), _money(d["cumulative"])]
                   for d in reversed(jr["daily"][-10:])]},
         {"heading": "Honest note", "kind": "text",
          "text": "Results here are after estimated charges. Paper fills are simulated. Past results, including "
                  "backtests, do not predict future results."}])
    from app.us.notes import build_us
    us_notes, us_home = await build_us(user_id, link, _note, _when)
    home["props"].update(us_home)
    notes += us_notes
    notes.append(home)
    notes.append(_note("approvals", "approvals", "", f"Approvals ({len(approvals)})", {},
                       [{"heading": "Waiting for you", "kind": "approvals", "items": approvals}]))
    notes.append(_note("positions", "positions", "", f"Open positions ({len(positions)})", {},
                       [{"heading": "Open", "kind": "table", "columns": ["Stock", "Side", "Qty", "Entry", "Stop", "Target", "Status", "Trade"],
                         "rows": [[link(sym_note(p["symbol"]), p["symbol"]), p["side"], p["qty"], _money(p["entry"]), _money(p["sl"]),
                                   _money(p["target"]), p["status"], link(f"trade/{p['trade_id']}", "trade")] for p in positions]}]))
    notes.append(_note("risk", "risk", "", "Risk and kill switch",
                       {"Halted": "YES" if risk_status.get("halted") else "no", "Reason": risk_status.get("reason", ""),
                        "Broker errors in a row": risk_status.get("broker_errors", 0),
                        "Drawdown": _money(risk_status.get("drawdown")), "Drawdown limit": _money(risk_status.get("drawdown_limit"))},
                       [{"heading": "Limits", "kind": "props", "props": {k: settings.get(k) for k in (
                           "capital", "risk_per_trade_pct", "max_capital", "max_daily_loss", "max_positions",
                           "max_portfolio_drawdown_pct", "max_broker_errors", "stale_feed_seconds", "approval_mode",
                           "semi_auto_max_order_value", "live_auto_confirmed", "last_entry_time", "squareoff_time") if k in settings}},
                        {"heading": "Kill switch", "kind": "kill"}]))

    def ref(payload: dict):
        for key, prefix in (("trade_id", "trade/"), ("signal_id", "signal/"), ("id", "backtest/")):
            if payload.get(key):
                return link(prefix + str(payload[key]), key.replace("_id", ""))
        return ""
    notes.append(_note("audit", "audit", "", "Audit log",
                       {"Chain": "intact" if chain["ok"] else f"BROKEN at entry {chain.get('broken_at_seq')}", "Entries": chain["events"]},
                       [{"heading": "Latest 300", "kind": "table", "columns": ["#", "Time (UTC)", "Event", "Linked", "Details"],
                         "rows": [[e["seq"], e["at"][:19].replace("T", " "), e["kind"], ref(e["payload"]),
                                   json.dumps(e["payload"], ensure_ascii=False)[:160]] for e in events]}]))

    notes += list(strategies.values()) + list(symbols.values()) + list(days.values())
    return finish(notes)


# ---------------------------------------------------------------------------
# Obsidian vault export
# ---------------------------------------------------------------------------

def _file(nid: str, notes_by_id: dict) -> str:
    n = notes_by_id[nid]
    name = re.sub(r'[\\/:*?"<>|#^\[\]]', "-", n["title"]).strip()
    return f"{n['folder']}/{name}" if n["folder"] else name


def _md(value, notes_by_id) -> str:
    if isinstance(value, dict) and "link" in value:
        return f"[[{_file(value['link'], notes_by_id)}|{value['text']}]]" if value["link"] in notes_by_id else value["text"]
    if isinstance(value, list):
        return ", ".join(_md(v, notes_by_id) for v in value)
    return "" if value is None else str(value).replace("|", "\\|").replace("\n", " ")


def to_markdown(note: dict, notes_by_id: dict) -> str:
    out = ["---", f"type: {note['type']}"]
    for k, v in note["props"].items():
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            out.append(f"{json.dumps(k)}: {v}")
        else:
            out.append(f"{json.dumps(k)}: {json.dumps(_md(v, notes_by_id), ensure_ascii=False)}")
    out += ["---", "", f"# {note['title']}", ""]
    for sec in note["sections"]:
        out.append(f"## {sec['heading']}")
        kind = sec["kind"]
        if kind == "text":
            out.append(sec["text"])
        elif kind == "props":
            out += [f"- **{k}**: {_md(v, notes_by_id)}" for k, v in sec["props"].items()]
        elif kind == "list":
            out += [f"- {_md(i, notes_by_id)}" for i in sec["items"]] or ["- (none)"]
        elif kind == "table":
            out.append("| " + " | ".join(sec["columns"]) + " |")
            out.append("|" + "---|" * len(sec["columns"]))
            out += ["| " + " | ".join(_md(c, notes_by_id) for c in row) + " |" for row in sec["rows"]]
        elif kind == "approvals":
            out += [f"- {a['action']} {a['symbol']} ×{a['qty']} at {a['entry']} (stop {a['sl']}, target {a['target']})"
                    for a in sec["items"]] or ["- (none)"]
        elif kind == "kill":
            out.append("Use the dashboard or POST /api/risk/kill to halt trading.")
        elif kind == "us_plan":
            out.append(f"Status: {sec['status'].replace('_', ' ')}. {sec.get('note', '')} "
                       "Approve or reject in the dashboard.")
        out.append("")
    return "\n".join(out)


def vault_zip(notes: list[dict]) -> bytes:
    import io
    import zipfile
    by_id = {n["id"]: n for n in notes}
    buf = io.BytesIO()
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for n in notes:
            z.writestr(f"NEXUS/{_file(n['id'], by_id)}.md", to_markdown(n, by_id))
        z.writestr("NEXUS/README.md", f"# NEXUS vault\n\nExported {stamp}. Open this folder as a vault in Obsidian; start at [[Home]].\n"
                                      "It is a snapshot: export again for fresh numbers.\n")
    return buf.getvalue()
