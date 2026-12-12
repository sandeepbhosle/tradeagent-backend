"""US runner, guardrails, calendar and IBKR adapter against fakes. No network, no real IBKR."""

import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from synthetic_daily import universe_bars  # noqa: E402

from app.models.database import UsOrder, UsPlan, init_db, session_factory  # noqa: E402
from app.trading.store import Store  # noqa: E402
from app.us import guard, nyse, planner  # noqa: E402
from app.us.ibkr import IBKRClient, IBKRError  # noqa: E402
from app.us.runner import UsRunner, UsService, clean_settings  # noqa: E402

DAY = date(2026, 12, 10)        # a Thursday


def _bars_until(day: date, seed=1):
    bars = universe_bars(years=8, seed=seed)
    # re-date the synthetic series so the last bar is `day`
    out = {}
    for sym, rows in bars.items():
        d, dated = day, []
        for r in reversed(rows):
            dated.append({"date": d.isoformat(), "close": r["close"]})
            d = nyse.previous_trading_day(d)
        out[sym] = list(reversed(dated))
    return out


class FakeClient:
    """Stands in for IBKRClient. Shared state lives on the class so tests can inspect it."""
    state = {}

    def __init__(self, host, port, client_id, account):
        self.account = account

    @classmethod
    def reset(cls, **kw):
        cls.state = {"account": "DU123456", "nav": 100000.0, "cash": 100000.0, "positions": {},
                     "bars": _bars_until(DAY), "placed": [], "open": [], "fills": [], "down": False,
                     "fail_symbol": None, **kw}

    async def connect(self):
        if self.state["down"]:
            raise IBKRError("Cannot reach IB Gateway")
        self.account = self.state["account"]
        return self.account

    async def disconnect(self):
        pass

    async def daily_bars(self, symbol, through):
        rows = [r for r in self.state["bars"].get(symbol, []) if r["date"] <= through.isoformat()]
        if not rows:
            raise IBKRError(f"No price history from IBKR for {symbol}")
        return rows

    async def account_values(self):
        return {"nav": self.state["nav"], "cash": self.state["cash"], "account_type": "", "currency": "USD"}

    def positions(self):
        return {k: {"qty": v, "avg_cost": 1.0, "sec_type": "STK"} for k, v in self.state["positions"].items()}

    def our_open_orders(self):
        return list(self.state["open"])

    async def place_moc(self, symbol, side, qty, ref):
        if symbol == self.state["fail_symbol"]:
            raise IBKRError("rejected")
        self.state["placed"].append({"symbol": symbol, "side": side, "qty": qty, "ref": ref})
        return {"order_id": len(self.state["placed"]), "perm_id": 0, "status": "PreSubmitted"}

    async def our_fills(self):
        return list(self.state["fills"])


@pytest.fixture
async def db(fresh_db):
    await init_db()
    FakeClient.reset()
    yield


MORNING = datetime(2026, 12, 11, 9, 0, tzinfo=nyse.NY)     # the morning after DAY's close


def runner(**settings):
    return UsRunner("u1", {"mode": "paper", **settings}, client_factory=FakeClient, clock=lambda: MORNING)


# ---- pure parts ----------------------------------------------------------------------------

def test_calendar():
    assert not nyse.is_trading_day(date(2026, 12, 25))          # Christmas
    assert not nyse.is_trading_day(date(2026, 11, 26))          # Thanksgiving
    assert nyse.close_time(date(2026, 11, 27)) == nyse.EARLY_CLOSE
    assert nyse.close_time(date(2026, 12, 24)) == nyse.EARLY_CLOSE
    assert not nyse.is_trading_day(date(2026, 4, 3))            # Good Friday 2026
    assert not nyse.is_trading_day(date(2026, 6, 19))           # Juneteenth
    assert not nyse.is_trading_day(date(2026, 7, 3))            # July 4 is a Saturday: closed Friday
    assert nyse.next_trading_day(date(2026, 12, 24)) == date(2026, 12, 28)
    assert nyse.is_trading_day(date(2027, 12, 31))              # New Year on Saturday: Friday stays open
    assert nyse.sessions_between(date(2026, 12, 21), date(2026, 12, 28)) == 4


def test_account_check():
    assert guard.check_account("paper", "DU1") is None
    assert "live account" in guard.check_account("paper", "U1")
    assert "paper account" in guard.check_account("live", "DU1")
    assert guard.check_account("live", "U1") is None
    assert guard.check_account("paper", "")


def test_guard_rules():
    prices = {"SPY": 500.0, "TLT": 100.0, "XYZ": 10.0}
    wl = {"SPY", "TLT"}
    ok, bad = guard.check_orders(
        [{"symbol": "XYZ", "side": "BUY", "qty": 1}, {"symbol": "TLT", "side": "SELL", "qty": 5},
         {"symbol": "SPY", "side": "BUY", "qty": 1000}],
        nav=100000, cash=1000, held={"TLT": 2}, prices=prices, whitelist=wl)
    reasons = " | ".join(b["reason"] for b in bad)
    assert "not on the allowed list" in reasons
    assert "no short selling" in reasons
    assert "over 35.0% of NAV" in reasons
    assert ok == []


def test_guard_cuts_buys_to_cash():
    ok, bad = guard.check_orders([{"symbol": "SPY", "side": "BUY", "qty": 50}], nav=100000, cash=10000, held={},
                                 prices={"SPY": 500.0}, whitelist={"SPY"})
    assert ok[0]["qty"] < 50 and "cut" in ok[0]["note"]
    assert ok[0]["qty"] * 500 <= 10000 - 1000


def test_guard_uses_sale_proceeds():
    ok, _ = guard.check_orders([{"symbol": "TLT", "side": "SELL", "qty": 200}, {"symbol": "SPY", "side": "BUY", "qty": 30}],
                               nav=50000, cash=0, held={"TLT": 200}, prices={"TLT": 100.0, "SPY": 500.0},
                               whitelist={"SPY", "TLT"})
    assert {o["symbol"]: o["qty"] for o in ok} == {"TLT": 200, "SPY": 30}


def test_planner_exits_only_between_rebalances():
    targets = {"SPY": 0.0, "TLT": 0.5}
    orders, rows = planner.make_orders(targets, nav=10000, held={"SPY": 10, "MANUAL": 3}, prices={"SPY": 100, "TLT": 100},
                                       band=0.03, full_rebalance=False)
    assert orders == [{"symbol": "SPY", "side": "SELL", "qty": 10}]
    assert next(r for r in rows if r["symbol"] == "MANUAL")["action"] == "left alone"
    orders, _ = planner.make_orders(targets, nav=10000, held={"SPY": 10}, prices={"SPY": 100, "TLT": 100},
                                    band=0.03, full_rebalance=True)
    assert orders[0]["side"] == "SELL" and {"symbol": "TLT", "side": "BUY", "qty": 50} in orders


def test_settings_cleaned():
    s = clean_settings({"mode": "margin", "approval": "yolo", "cash_buffer_pct": 99, "evil": 1, "symbols": ["spy"]})
    assert s["mode"] == "paper" and s["approval"] == "always" and s["cash_buffer_pct"] == 10.0
    assert "evil" not in s and s["symbols"] == ["SPY"]


# ---- runner cycle --------------------------------------------------------------------------

async def test_plan_then_approve_then_place_then_reconcile(db):
    r = runner()
    plan = await r.after_close(DAY)
    assert plan["status"] == "awaiting_approval"
    assert plan["session_date"] == "2026-12-11"
    assert plan["orders"] and all(o["side"] == "BUY" for o in plan["orders"])
    assert sum(o["qty"] * plan["prices"][o["symbol"]] for o in plan["orders"]) <= 100000 * 0.99
    assert (await r.after_close(DAY))["id"] == plan["id"]                 # idempotent

    assert (await r.place(date(2026, 12, 11)))["why"] == "not approved"   # unapproved plans expire
    assert (await r._plan_for(id=plan["id"])).status == "expired"


async def test_full_cycle(db):
    r = runner()
    plan = await r.after_close(DAY)
    ok, _ = await r.approve(plan["id"])
    assert ok
    assert not (await r.approve(plan["id"]))[0]                           # no double approval
    res = await r.place(date(2026, 12, 11))
    assert res["placed"] == len(plan["orders"]) and res["placed"] > 0
    assert all(p["ref"].startswith("nexus-us-") for p in FakeClient.state["placed"])
    again = await r.place(date(2026, 12, 11))                              # never twice
    assert again["placed"] == 0 and len(FakeClient.state["placed"]) == res["placed"]

    FakeClient.state["fills"] = [{"ref": p["ref"], "qty": p["qty"], "price": 10.0, "commission": 1.0}
                                 for p in FakeClient.state["placed"][:-1]]
    rec = await r.reconcile(date(2026, 12, 11))
    statuses = [o["status"] for o in rec["orders"]]
    assert statuses.count("filled") == len(statuses) - 1 and "not filled" in statuses
    assert (await r._plan_for(id=plan["id"])).status == "done"


async def test_kill_switch_blocks_placement(db):
    r = runner()
    plan = await r.after_close(DAY)
    await r.approve(plan["id"])
    await Store("u1").set_risk_state(True, "test")
    res = await r.place(date(2026, 12, 11))
    assert res["why"] == "kill switch" and FakeClient.state["placed"] == []


async def test_wrong_account_type_blocks(db):
    FakeClient.reset(account="U999")
    plan = await runner(mode="paper").after_close(DAY)
    assert plan["status"] == "blocked" and "live account" in plan["note"]


async def test_stale_data_blocks_and_retry_updates(db):
    FakeClient.state["bars"]["SPY"] = FakeClient.state["bars"]["SPY"][:-1]
    r = runner()
    p1 = await r.after_close(DAY)
    assert p1["status"] == "blocked" and "SPY" in p1["note"]
    p2 = await r.after_close(DAY)
    assert p2["id"] == p1["id"]
    FakeClient.reset()
    p3 = await r.after_close(DAY)                                          # data arrived: real plan now
    assert p3["status"] == "awaiting_approval"


async def test_gateway_down(db):
    FakeClient.reset(down=True)
    plan = await runner().after_close(DAY)
    assert plan["status"] == "blocked" and "IB Gateway" in plan["note"]


async def test_open_orders_stop_placement(db):
    r = runner()
    plan = await r.after_close(DAY)
    await r.approve(plan["id"])
    FakeClient.state["open"] = [{"order_id": 9}]
    res = await r.place(date(2026, 12, 11))
    assert res["placed"] == 0 and "already open orders" in res["why"]


async def test_one_rejected_order_does_not_stop_others(db):
    r = runner()
    plan = await r.after_close(DAY)
    await r.approve(plan["id"])
    FakeClient.state["fail_symbol"] = plan["orders"][0]["symbol"]
    res = await r.place(date(2026, 12, 11))
    assert res["placed"] == len(plan["orders"]) - 1
    assert res["not_sent"][0]["symbol"] == plan["orders"][0]["symbol"]


async def test_auto_approval_rules(db):
    assert (await runner(approval="auto").after_close(DAY))["status"] == "approved"      # paper: yes
    FakeClient.reset(account="U1")
    live = await UsRunner("u2", {"mode": "live", "approval": "auto", "live_auto_confirmed": True},
                          client_factory=FakeClient, clock=lambda: MORNING).after_close(DAY)
    assert live["status"] == "awaiting_approval" and "passed backtest" in live["note"]  # no validation yet


async def test_placement_recomputes_from_fresh_account(db):
    r = runner()
    plan = await r.after_close(DAY)
    await r.approve(plan["id"])
    FakeClient.state["cash"] = 20000.0                     # money left the account since the plan
    res = await r.place(date(2026, 12, 11))
    spent = sum(o["qty"] * plan["prices"][o["symbol"]] for o in res["orders"] if o["side"] == "BUY")
    assert spent <= 20000


async def test_scheduler_windows(db):
    svc = UsService(client_factory=FakeClient, clock=lambda: MORNING)
    from app.us.runner import save_settings
    await save_settings("u1", {"mode": "paper", "approval": "auto"})
    after = datetime(2026, 12, 10, 16, 25, tzinfo=nyse.NY)
    await svc.tick("u1", after)
    async with session_factory()() as s:
        plans = (await s.execute(__import__("sqlalchemy").select(UsPlan))).scalars().all()
    assert len(plans) == 1 and plans[0].status == "approved"
    await svc.tick("u1", datetime(2026, 12, 11, 15, 30, tzinfo=nyse.NY))     # too early
    assert FakeClient.state["placed"] == []
    await svc.tick("u1", datetime(2026, 12, 11, 15, 42, tzinfo=nyse.NY))     # in the window
    assert FakeClient.state["placed"]
    n = len(FakeClient.state["placed"])
    await svc.tick("u1", datetime(2026, 12, 11, 15, 45, tzinfo=nyse.NY))
    assert len(FakeClient.state["placed"]) == n


async def test_missed_window_expires_instead_of_placing_late(db):
    svc = UsService(client_factory=FakeClient, clock=lambda: MORNING)
    from app.us.runner import save_settings
    await save_settings("u1", {"mode": "paper", "approval": "auto"})
    await svc.tick("u1", datetime(2026, 12, 10, 16, 25, tzinfo=nyse.NY))
    svc._done["u1"] = set()                                   # server restarted
    await svc.tick("u1", datetime(2026, 12, 11, 15, 55, tzinfo=nyse.NY))
    assert FakeClient.state["placed"] == []
    async with session_factory()() as s:
        p = (await s.execute(__import__("sqlalchemy").select(UsPlan))).scalars().first()
    assert p.status == "expired"


# ---- IBKR adapter against a fake ib_async.IB ---------------------------------------------------

class FakeIB:
    def __init__(self, accounts=("DU1",)):
        self.accounts, self.connected, self.orders = list(accounts), False, []

    async def connectAsync(self, host, port, clientId, timeout, account):
        self.connected = True

    def isConnected(self):
        return self.connected

    def disconnect(self):
        self.connected = False

    def managedAccounts(self):
        return self.accounts

    async def qualifyContractsAsync(self, c):
        c.conId = 1
        return [c]

    async def reqHistoricalDataAsync(self, contract, **kw):
        assert kw["whatToShow"] == "ADJUSTED_LAST" and kw["endDateTime"] == ""
        return [SimpleNamespace(date=date(2026, 12, 9), close=10.0), SimpleNamespace(date=date(2026, 12, 10), close=11.0),
                SimpleNamespace(date=date(2026, 12, 11), close=12.0)]

    async def accountSummaryAsync(self, account):
        return [SimpleNamespace(account="DU1", tag="NetLiquidation", value="1000.5", currency="USD"),
                SimpleNamespace(account="DU1", tag="TotalCashValue", value="200", currency="USD"),
                SimpleNamespace(account="OTHER", tag="NetLiquidation", value="9", currency="USD")]

    def placeOrder(self, contract, order):
        self.orders.append((contract, order))
        return SimpleNamespace(order=SimpleNamespace(orderId=5, permId=7), orderStatus=SimpleNamespace(status="PreSubmitted"))


async def test_adapter(tmp_path):
    ib = FakeIB()
    c = IBKRClient(ib_factory=lambda: ib, cache_dir=str(tmp_path))
    assert await c.connect() == "DU1"
    bars = await c.daily_bars("SPY", through=date(2026, 12, 10))
    assert bars[-1] == {"date": "2026-12-10", "close": 11.0}            # unfinished session dropped
    assert (tmp_path / "us_bars" / "SPY.csv").exists()
    v = await c.account_values()
    assert v["nav"] == 1000.5 and v["cash"] == 200
    res = await c.place_moc("SPY", "BUY", 3, "nexus-us-x")
    order = ib.orders[0][1]
    assert order.orderType == "MOC" and order.totalQuantity == 3 and order.account == "DU1" and order.orderRef == "nexus-us-x"
    assert res["order_id"] == 5
    with pytest.raises(IBKRError):
        await c.place_moc("SPY", "BUY", 3, "someone-else")


async def test_adapter_refuses_unknown_account(tmp_path):
    c = IBKRClient(account="DU9", ib_factory=lambda: FakeIB(["DU1"]), cache_dir=str(tmp_path))
    with pytest.raises(IBKRError, match="not in this gateway login"):
        await c.connect()
    c2 = IBKRClient(ib_factory=lambda: FakeIB(["DU1", "DU2"]), cache_dir=str(tmp_path))
    with pytest.raises(IBKRError, match="several accounts"):
        await c2.connect()


async def test_old_plans_expire_and_cannot_be_approved(db):
    r = runner()
    plan = await r.after_close(DAY)                     # orders for 2026-12-11
    assert await r.expire_stale(datetime(2026, 12, 11, 12, 0, tzinfo=nyse.NY)) == 0
    assert await r.expire_stale(datetime(2026, 12, 11, 15, 55, tzinfo=nyse.NY)) == 1
    ok, msg = await r.approve(plan["id"])
    assert not ok and "expired" in msg
