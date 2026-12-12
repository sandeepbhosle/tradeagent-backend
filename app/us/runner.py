"""
Daily cycle of the US portfolio (all times New York):

  close + 20 min   reconcile today's fills, save the account value, then make the plan for the
                   next session from today's closes.  (About 02:00-03:00 in India.)
  during the day   you approve or reject the plan (default), or it is approved automatically
                   (paper: allowed; live: only after the backtest passed validation AND you confirmed).
  close - 20 min   if approved and the kill switch is off: re-read the account, recompute share
                   counts from the approved weights, run the LRS checks again, place market-on-close
                   orders. A plan that was not approved by then expires; the next close makes a new one.

The backtest uses the same timing: signal on one close, trade at the next close.
"""

import asyncio
import json
import logging
from datetime import date, datetime, timedelta

from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError

from app.models.database import UsNav, UsOrder, UsPlan, UsSettings, session_factory, utcnow
from app.trading.store import Store
from app.us import backtest, guard, nyse, planner
from app.us.ibkr import ORDER_REF_PREFIX, IBKRClient, IBKRError
from app.us.strategy import PortfolioParams, target_weights
from app.us.universe import CASH, universe_from

logger = logging.getLogger("tradeagent.us")

DEFAULTS = {
    "us_enabled": False,
    "mode": "paper",                  # paper / live
    "approval": "always",             # always (you approve each plan) / auto
    "live_auto_confirmed": False,     # auto in live also needs this AND a passed backtest
    "ibkr_host": "127.0.0.1",
    "ibkr_port": 4002,                # IB Gateway paper 4002, live 4001
    "ibkr_client_id": 17,
    "ibkr_account": "",
    "symbols": [],                    # empty = default list
    "params": {},
    "park_cash": True,                # keep idle cash in the T-bill ETF
    "cash_buffer_pct": 1.0,
}
PLACE_BEFORE_CLOSE = timedelta(minutes=20)
PLACE_DEADLINE = timedelta(minutes=12)     # NYSE/Nasdaq stop taking MOC orders 10 minutes before the close
PLAN_AFTER_CLOSE = timedelta(minutes=20)
PLAN_RETRY = timedelta(minutes=15)


def clean_settings(raw: dict | None) -> dict:
    s = {**DEFAULTS, **{k: v for k, v in (raw or {}).items() if k in DEFAULTS}}
    s["mode"] = s["mode"] if s["mode"] in ("paper", "live") else "paper"
    s["approval"] = s["approval"] if s["approval"] in ("always", "auto") else "always"
    s["ibkr_port"] = int(s["ibkr_port"])
    s["ibkr_client_id"] = int(s["ibkr_client_id"])
    s["symbols"] = [a.symbol for a in universe_from(s["symbols"])]
    s["params"] = PortfolioParams.from_dict(s["params"]).to_dict()
    s["cash_buffer_pct"] = min(10.0, max(0.0, float(s["cash_buffer_pct"])))
    for k in ("us_enabled", "live_auto_confirmed", "park_cash"):
        s[k] = bool(s[k])
    return s


async def load_settings(user_id: str) -> dict:
    async with session_factory()() as s:
        row = await s.get(UsSettings, user_id)
    return clean_settings(json.loads(row.settings_json) if row and row.settings_json else {})


async def save_settings(user_id: str, raw: dict) -> dict:
    clean = clean_settings(raw)
    async with session_factory()() as s:
        row = await s.get(UsSettings, user_id) or UsSettings(user_id=user_id)
        row.settings_json, row.updated_at = json.dumps(clean), utcnow()
        s.add(row)
        await s.commit()
    return clean


def plan_dict(p: UsPlan) -> dict:
    return {"id": p.id, "mode": p.mode, "account": p.account, "bar_date": p.bar_date, "session_date": p.session_date,
            "full_rebalance": bool(p.full_rebalance), "status": p.status, "nav": p.nav, "cash": p.cash,
            "params_hash": p.params_hash, "note": p.note, "created_at": p.created_at.isoformat() if p.created_at else None,
            "approved_at": p.approved_at.isoformat() if p.approved_at else None,
            **(json.loads(p.plan_json) if p.plan_json else {})}


class UsRunner:
    def __init__(self, user_id: str, settings: dict, client_factory=IBKRClient, store: Store | None = None, notify=None,
                 clock=None):
        self.user_id = user_id
        self.clock = clock or (lambda: nyse.now_ny())
        self.s = clean_settings(settings)
        self.client_factory = client_factory
        self.store = store or Store(user_id)
        self.notify = notify
        self.params = PortfolioParams.from_dict(self.s["params"])
        self.assets = universe_from(self.s["symbols"])
        self.whitelist = {a.symbol for a in self.assets} | {CASH.symbol}

    def _client(self):
        return self.client_factory(host=self.s["ibkr_host"], port=self.s["ibkr_port"],
                                   client_id=self.s["ibkr_client_id"], account=self.s["ibkr_account"])

    async def _tell(self, kind: str, data: dict):
        await self.store.audit(kind, data)
        if self.notify:
            try:
                await self.notify(self.user_id, {"type": kind, **data})
            except Exception:  # noqa: BLE001 - a failed message never stops trading logic
                logger.warning("US notify failed")

    async def _plan_for(self, **where) -> UsPlan | None:
        async with session_factory()() as s:
            q = select(UsPlan).where(UsPlan.user_id == self.user_id)
            for k, v in where.items():
                q = q.where(getattr(UsPlan, k) == v)
            return (await s.execute(q.order_by(UsPlan.created_at.desc()).limit(1))).scalar_one_or_none()

    async def _save_plan(self, **fields) -> dict:
        async with session_factory()() as s:
            row = UsPlan(user_id=self.user_id, **fields)
            s.add(row)
            await s.commit()
            return plan_dict(row)

    async def _set_status(self, plan_id: str, status: str, note: str | None = None, only_if: str | None = None) -> bool:
        async with session_factory()() as s:
            q = update(UsPlan).where(UsPlan.id == plan_id, UsPlan.user_id == self.user_id)
            if only_if:
                q = q.where(UsPlan.status == only_if)
            values = {"status": status}
            if note is not None:
                values["note"] = note
            res = await s.execute(q.values(**values))
            await s.commit()
            return res.rowcount == 1

    async def _snapshot(self, day: date, values: dict, positions: dict, account: str):
        async with session_factory()() as s:
            old = (await s.execute(select(UsNav).where(UsNav.user_id == self.user_id, UsNav.date == day.isoformat(),
                                                       UsNav.mode == self.s["mode"]))).scalar_one_or_none()
            row = old or UsNav(user_id=self.user_id, date=day.isoformat(), mode=self.s["mode"])
            row.account, row.nav, row.cash = account, values["nav"], values["cash"]
            row.positions_json = json.dumps(positions)
            s.add(row)
            await s.commit()

    async def _full_rebalance_due(self, session_date: date) -> bool:
        async with session_factory()() as s:
            last = (await s.execute(select(UsPlan).where(UsPlan.user_id == self.user_id, UsPlan.mode == self.s["mode"],
                                                         UsPlan.full_rebalance.is_(True),
                                                         UsPlan.status.in_(["placed", "done"]))
                                    .order_by(UsPlan.session_date.desc()).limit(1))).scalar_one_or_none()
        if not last:
            return True
        return nyse.sessions_between(date.fromisoformat(last.session_date), session_date) >= max(1, self.params.rebalance_every)

    # ---------------------------------------------------------------------------------------
    async def after_close(self, day: date) -> dict:
        """Make the plan for the session after `day` from `day`'s closes. Safe to call twice."""
        existing = await self._plan_for(bar_date=day.isoformat(), mode=self.s["mode"])
        if existing and existing.status != "blocked":
            return plan_dict(existing)
        session = nyse.next_trading_day(day)
        base = {"mode": self.s["mode"], "bar_date": day.isoformat(), "session_date": session.isoformat(),
                "params_hash": backtest.params_hash(self.params.to_dict(), [a.symbol for a in self.assets])}
        client = self._client()
        try:
            account = await client.connect()
            base["account"] = account
            bad = guard.check_account(self.s["mode"], account)
            if bad:
                return await self._blocked(base, bad)
            await self.reconcile(day, client)
            bars, stale = {}, []
            for sym in sorted(self.whitelist):
                try:
                    rows = await client.daily_bars(sym, through=day)
                except IBKRError as e:
                    if sym in {a.symbol for a in self.assets} and sym != CASH.symbol:
                        return await self._blocked(base, str(e))
                    rows = []
                if rows and rows[-1]["date"] != day.isoformat():
                    stale.append(sym)
                bars[sym] = rows
            if stale:
                return await self._blocked(base, f"no closing price for {day} yet: {', '.join(stale)}")
            values = await client.account_values()
            positions = client.positions()
        except IBKRError as e:
            return await self._blocked(base, str(e))
        finally:
            await client.disconnect()

        await self._snapshot(day, values, positions, account)
        days, prices, _ = backtest.align(bars, self.assets)
        weights, reasons = target_weights(prices, self.assets, self.params)
        last = {sym: rows[-1]["close"] for sym, rows in bars.items() if rows}
        targets = planner.target_map(weights, self.assets, self.s["park_cash"] and CASH.symbol in last,
                                     self.s["cash_buffer_pct"])
        held = {k: v["qty"] for k, v in positions.items()}
        full = await self._full_rebalance_due(session)
        orders, rows = planner.make_orders(targets, nav=values["nav"], held=held, prices=last,
                                           band=self.params.rebalance_band, full_rebalance=full)
        ok, refused = guard.check_orders(orders, nav=values["nav"], cash=values["cash"], held=held, prices=last,
                                         whitelist=self.whitelist,
                                         cfg=guard.GuardConfig(cash_buffer_pct=self.s["cash_buffer_pct"]))
        status, note = "awaiting_approval", "Waiting for your approval"
        if not ok:
            status, note = "no_trades", "Nothing to trade at the next close"
        elif self.s["approval"] == "auto":
            if self.s["mode"] == "paper":
                status, note = "approved", "Approved automatically (paper)"
            elif self.s["live_auto_confirmed"] and await self.store.validation_passed(base["params_hash"]):
                status, note = "approved", "Approved automatically (live: backtest passed and you confirmed auto)"
            else:
                note = "Live auto-approval needs a passed backtest for these settings and your confirmation"
        detail = {"targets": {k: round(v, 4) for k, v in targets.items()}, "reasons": reasons, "rows": rows,
                  "prices": last, "orders": ok, "refused": refused, "held": held, "symbols": sorted(self.whitelist)}
        plan = await self._save_plan(**base, full_rebalance=full, status=status, nav=values["nav"], cash=values["cash"],
                                     plan_json=json.dumps(detail), note=note,
                                     approved_at=utcnow() if status == "approved" else None)
        await self._tell("us_plan", {"plan_id": plan["id"], "session_date": plan["session_date"], "status": status,
                                     "orders": ok, "refused": refused, "nav": values["nav"], "mode": self.s["mode"]})
        return plan

    async def _blocked(self, base: dict, why: str) -> dict:
        old = await self._plan_for(bar_date=base["bar_date"], mode=base["mode"], status="blocked")
        if old:                                   # a retry that failed again: update, do not pile up rows
            await self._set_status(old.id, "blocked", why)
            old.note = why
            return plan_dict(old)
        plan = await self._save_plan(**base, status="blocked", note=why, plan_json=json.dumps({}))
        await self._tell("us_plan_blocked", {"plan_id": plan["id"], "bar_date": base["bar_date"], "reason": why})
        return plan

    async def expire_stale(self, now: datetime | None = None) -> int:
        """Plans whose order window has passed can no longer be approved or placed."""
        now = now or self.clock()
        today = now.date()
        close = nyse.close_time(today)
        cutoff_passed = close is None or now >= datetime.combine(today, close, tzinfo=nyse.NY) - PLACE_DEADLINE
        async with session_factory()() as s:
            rows = (await s.execute(select(UsPlan).where(UsPlan.user_id == self.user_id,
                                                         UsPlan.status.in_(["awaiting_approval", "approved"])))).scalars().all()
            n = 0
            for p in rows:
                if p.session_date < today.isoformat() or (p.session_date == today.isoformat() and cutoff_passed):
                    p.status, p.note = "expired", "The order window before that close has passed"
                    n += 1
            await s.commit()
        return n

    async def approve(self, plan_id: str) -> tuple[bool, str]:
        await self.expire_stale()
        if not await self._set_status(plan_id, "approved", "Approved by you", only_if="awaiting_approval"):
            p = await self._plan_for(id=plan_id)
            return False, f"This plan is {p.status if p else 'not found'}"
        async with session_factory()() as s:
            await s.execute(update(UsPlan).where(UsPlan.id == plan_id).values(approved_at=utcnow()))
            await s.commit()
        await self._tell("us_plan_approved", {"plan_id": plan_id})
        return True, "Approved; orders go in before the next close"

    async def reject(self, plan_id: str) -> bool:
        ok = await self._set_status(plan_id, "rejected", "Rejected by you", only_if="awaiting_approval") or \
            await self._set_status(plan_id, "rejected", "Rejected by you", only_if="approved")
        if ok:
            await self._tell("us_plan_rejected", {"plan_id": plan_id})
        return ok

    # ---------------------------------------------------------------------------------------
    async def place(self, session: date) -> dict:
        plan = await self._plan_for(session_date=session.isoformat(), mode=self.s["mode"])
        if not plan:
            return {"placed": 0, "why": "no plan for this session"}
        if plan.status == "awaiting_approval":
            await self._set_status(plan.id, "expired", "Not approved before the close", only_if="awaiting_approval")
            await self._tell("us_plan_expired", {"plan_id": plan.id})
            return {"placed": 0, "why": "not approved"}
        if plan.status != "approved":
            return {"placed": 0, "why": f"plan is {plan.status}"}
        risk = await self.store.get_risk_state()
        if risk and risk.get("halted"):
            await self._set_status(plan.id, "blocked", f"Kill switch is on: {risk.get('reason', '')}", only_if="approved")
            await self._tell("us_plan_blocked", {"plan_id": plan.id, "reason": "kill switch"})
            return {"placed": 0, "why": "kill switch"}
        if not await self._set_status(plan.id, "placing", only_if="approved"):
            return {"placed": 0, "why": "already being placed"}
        detail = json.loads(plan.plan_json or "{}")
        client = self._client()
        placed, failed = [], []
        try:
            account = await client.connect()
            bad = guard.check_account(self.s["mode"], account)
            if bad or account != plan.account:
                raise IBKRError(bad or f"Gateway is logged in to {account}, the plan was made for {plan.account}")
            if client.our_open_orders():
                raise IBKRError("There are already open orders from this app; not placing more")
            values = await client.account_values()
            held = {k: v["qty"] for k, v in client.positions().items()}
            prices = detail.get("prices", {})
            orders, rows = planner.make_orders(detail.get("targets", {}), nav=values["nav"], held=held, prices=prices,
                                               band=self.params.rebalance_band, full_rebalance=bool(plan.full_rebalance))
            ok, refused = guard.check_orders(orders, nav=values["nav"], cash=values["cash"], held=held, prices=prices,
                                             whitelist=self.whitelist,
                                             cfg=guard.GuardConfig(cash_buffer_pct=self.s["cash_buffer_pct"]))
            for o in ok:
                ref = f"{ORDER_REF_PREFIX}-{plan.id[:12]}-{o['symbol']}-{o['side']}"
                try:
                    async with session_factory()() as s:
                        s.add(UsOrder(user_id=self.user_id, plan_id=plan.id, ref=ref, symbol=o["symbol"], side=o["side"],
                                      qty=o["qty"], status="sending"))
                        await s.commit()
                except IntegrityError:
                    failed.append({**o, "reason": "already sent"})
                    continue
                try:
                    res = await client.place_moc(o["symbol"], o["side"], o["qty"], ref)
                    status = res["status"]
                    placed.append({**o, "order_id": res["order_id"]})
                except Exception as e:  # noqa: BLE001 - recorded per order, the others still go
                    status, res = "failed", {"order_id": None}
                    failed.append({**o, "reason": f"{type(e).__name__}: {e}"})
                async with session_factory()() as s:
                    await s.execute(update(UsOrder).where(UsOrder.ref == ref)
                                    .values(status=status, broker_order_id=res["order_id"], updated_at=utcnow()))
                    await s.commit()
            failed += [{**r, "reason": r.get("reason")} for r in refused]
        except IBKRError as e:
            await self._set_status(plan.id, "failed", str(e))
            await self._tell("us_orders_failed", {"plan_id": plan.id, "reason": str(e)})
            return {"placed": 0, "why": str(e)}
        finally:
            await client.disconnect()
        await self._set_status(plan.id, "placed" if placed else "failed",
                               f"{len(placed)} market-on-close orders sent" + (f", {len(failed)} not sent" if failed else ""))
        await self._tell("us_orders_placed", {"plan_id": plan.id, "placed": placed, "not_sent": failed})
        return {"placed": len(placed), "orders": placed, "not_sent": failed}

    async def reconcile(self, day: date, client=None) -> dict:
        """Record today's fills against this app's orders. Uses an open client when given."""
        plan = await self._plan_for(session_date=day.isoformat(), mode=self.s["mode"], status="placed")
        if not plan:
            return {"reconciled": 0}
        own = client is None
        client = client or self._client()
        try:
            if own:
                await client.connect()
            fills = await client.our_fills()
        finally:
            if own:
                await client.disconnect()
        by_ref: dict[str, list[dict]] = {}
        for f in fills:
            by_ref.setdefault(f["ref"], []).append(f)
        summary = []
        async with session_factory()() as s:
            rows = (await s.execute(select(UsOrder).where(UsOrder.plan_id == plan.id))).scalars().all()
            for r in rows:
                fs = by_ref.get(r.ref, [])
                qty = sum(f["qty"] for f in fs)
                r.filled = qty
                r.avg_price = sum(f["qty"] * f["price"] for f in fs) / qty if qty else None
                r.commission = round(sum(f["commission"] for f in fs), 4)
                r.status = "filled" if qty >= (r.qty or 0) and qty else ("partly filled" if qty else
                                                                          ("failed" if r.status == "failed" else "not filled"))
                r.updated_at = utcnow()
                summary.append({"symbol": r.symbol, "side": r.side, "qty": r.qty, "filled": qty, "avg_price": r.avg_price,
                                "commission": r.commission, "status": r.status})
            await s.commit()
        await self._set_status(plan.id, "done", f"{sum(1 for x in summary if x['status'] == 'filled')} of {len(summary)} orders filled")
        await self._tell("us_reconciled", {"plan_id": plan.id, "orders": summary})
        return {"reconciled": len(summary), "orders": summary}


# ---- scheduler ----------------------------------------------------------------------------

class UsService:
    """One loop per user with the US portfolio switched on. Runs inside the single server process."""

    def __init__(self, notify=None, client_factory=IBKRClient, clock=nyse.now_ny):
        self.notify, self.client_factory, self.clock = notify, client_factory, clock
        self._tasks: dict[str, asyncio.Task] = {}
        self._done: dict[str, set] = {}
        self._retry: dict[tuple, datetime] = {}

    async def runner(self, user_id: str) -> UsRunner:
        return UsRunner(user_id, await load_settings(user_id), self.client_factory, notify=self.notify, clock=self.clock)

    def running(self, user_id: str) -> bool:
        t = self._tasks.get(user_id)
        return bool(t and not t.done())

    def start(self, user_id: str):
        if not self.running(user_id):
            self._done[user_id] = set()
            self._tasks[user_id] = asyncio.create_task(self._loop(user_id))

    async def stop(self, user_id: str):
        t = self._tasks.pop(user_id, None)
        if t:
            t.cancel()
            try:
                await t
            except asyncio.CancelledError:
                pass

    async def stop_all(self):
        for uid in list(self._tasks):
            await self.stop(uid)

    async def tick(self, user_id: str, now: datetime | None = None):
        """One check of the clock; the loop calls this every 30 seconds."""
        now = now or self.clock()
        day = now.date()
        close = nyse.close_time(day)
        if close is None:
            return
        close_at = datetime.combine(day, close, tzinfo=nyse.NY)
        done = self._done.setdefault(user_id, set())
        if close_at - PLACE_BEFORE_CLOSE <= now < close_at - PLACE_DEADLINE and ("place", day) not in done:
            done.add(("place", day))
            await (await self.runner(user_id)).place(day)
        elif now >= close_at - PLACE_DEADLINE and ("place", day) not in done:
            done.add(("place", day))                       # missed the window (server was off): expire, never late
            r = await self.runner(user_id)
            p = await r._plan_for(session_date=day.isoformat(), mode=r.s["mode"])
            if p and p.status in ("awaiting_approval", "approved"):
                await r._set_status(p.id, "expired", "The order window before the close was missed")
                await r._tell("us_plan_expired", {"plan_id": p.id, "reason": "window missed"})
        if now >= close_at + PLAN_AFTER_CLOSE and ("plan", day) not in done:
            last_try = self._retry.get((user_id, day))
            if last_try and now - last_try < PLAN_RETRY:
                return
            self._retry[(user_id, day)] = now
            plan = await (await self.runner(user_id)).after_close(day)
            if plan.get("status") != "blocked":          # blocked (gateway down, data late): try again later
                done.add(("plan", day))

    async def _loop(self, user_id: str):
        while True:
            try:
                await self.tick(user_id)
            except asyncio.CancelledError:
                raise
            except Exception:  # noqa: BLE001 - keep the loop alive; the error is logged and audited
                logger.exception("US cycle failed")
                try:
                    await Store(user_id).audit("us_error", {"at": self.clock().isoformat()})
                except Exception:  # noqa: BLE001
                    pass
            await asyncio.sleep(30)
