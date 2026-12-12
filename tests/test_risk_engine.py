"""Central risk engine, kill switch, modes and duplicate protection in the agent."""

import asyncio

from app.trading.broker import OrderState
from app.trading.risk_engine import RiskEngine

from test_worker import BUY, FakeBroker, make, scripted, started


async def test_broker_errors_halt_and_persist():
    saved = []

    async def persist(h, r):
        saved.append((h, r))
    e = RiskEngine(capital=100000, max_broker_errors=3, persist=persist)
    await e.broker_error("a")
    await e.broker_error("b")
    e.broker_ok()                     # a success resets the count
    await e.broker_error("c")
    await e.broker_error("d")
    assert not e.halted
    await e.broker_error("e")
    assert e.halted and saved[-1][0] is True and "broker errors" in saved[-1][1]
    await e.resume()
    assert not e.halted and saved[-1] == (False, "")


async def test_portfolio_drawdown_halts():
    e = RiskEngine(capital=100000, max_drawdown_pct=10)
    e.load_equity([5000, 2000])        # peak 7,000
    await e.trade_closed(-9000)        # equity -2,000: drawdown 9,000
    assert not e.halted
    await e.trade_closed(-1500)        # drawdown 10,500 >= 10,000
    assert e.halted and "drawdown" in e.reason


def test_stale_feed():
    e = RiskEngine(capital=1, stale_after_seconds=60, feed_grace_seconds=120)
    assert not e.stale("X", mono=1000)                 # no live feed at all: not judged
    e.feed_started = 1000
    assert not e.stale("X", mono=1100)                 # still in the start-up grace
    assert e.stale("X", mono=1121)                     # feed running, never a tick for X
    e.tick("X", mono=1200)
    assert not e.stale("X", mono=1250) and e.stale("X", mono=1261)


async def test_kill_switch_stops_new_orders_and_clears_approvals():
    w = await started(make({"approval_mode": "always"}))
    await w.analyse("RELIANCE")
    assert len(w.pending) == 1
    await w.kill("test")
    assert w.pending == {} and w.engine.halted
    ok, msg = await w.risk_gate()
    assert not ok and "halted" in msg
    decide_calls = len(w._decide.calls)
    await w.analyse("RELIANCE")
    assert len(w._decide.calls) == decide_calls and w.broker.calls == []
    await w.resume()
    assert (await w.risk_gate())[0]


async def test_kill_with_flatten_closes_open_positions():
    w = await started(make())
    await w.analyse("RELIANCE")
    assert w.positions[0].status == "open"
    await w.kill("test", flatten=True)
    assert w.positions[0].status == "closed"


async def test_kill_cancels_an_unfilled_live_entry():
    broker = FakeBroker(live=True, entry_states=[OrderState("OPEN")])
    w = await started(make({"trade_mode": "live", "approval_mode": "always", "entry_timeout_seconds": 30},
                           broker=broker))
    await w.analyse("RELIANCE")
    await w.approve()
    await asyncio.sleep(0)
    await w.kill("test")
    assert ("cancel", w.positions[0].entry_order_id) in broker.calls
    assert w.positions[0].status == "cancelled" and not any(c[0] == "stop" for c in broker.calls)


async def test_one_position_per_symbol():
    decide = scripted(BUY)
    w = await started(make(decide=decide))
    await w.analyse("RELIANCE")
    await w.analyse("RELIANCE")            # already holding RELIANCE: no second analysis or order
    assert len(decide.calls) == 1
    assert len([c for c in w.broker.calls if c[0] == "entry"]) == 1


async def test_a_signal_is_never_executed_twice():
    w = await started(make({"approval_mode": "always"}))
    await w.analyse("RELIANCE")
    signal = next(iter(w.pending.values()))[0]
    await w.approve()
    await w.open_position(signal)          # a retry or a double click
    assert len([c for c in w.broker.calls if c[0] == "entry"]) == 1


async def test_failed_entries_trip_the_breaker():
    class Failing(FakeBroker):
        async def place_entry(self, *a, **k):
            raise RuntimeError("rejected")
    w = await started(make({"max_broker_errors": 2, "watchlist": ["A", "B", "C"]}, broker=Failing()))
    await w.analyse("A")
    await w.analyse("B")
    assert w.engine.halted
    ok, _ = await w.risk_gate()
    assert not ok


async def test_semi_mode_needs_approval_only_above_the_limit():
    w = await started(make({"approval_mode": "semi", "semi_auto_max_order_value": 20000}))
    # 125 shares x 100 = 12,500: under the limit, so it goes straight through.
    await w.analyse("RELIANCE")
    assert w.pending == {} and w.positions
    w2 = await started(make({"approval_mode": "semi", "semi_auto_max_order_value": 5000}))
    await w2.analyse("RELIANCE")
    assert len(w2.pending) == 1 and not w2.positions


async def test_automatic_live_trading_needs_a_passing_validation():
    import pytest

    class Store:
        def __init__(self, passed):
            self.passed = passed

        async def get_risk_state(self):
            return None

        async def closed_nets(self, mode):
            return []

        async def set_risk_state(self, *a):
            pass

        async def validation_passed(self, h):
            return self.passed

        async def audit(self, *a):
            pass

    cfg = {"trade_mode": "live", "approval_mode": "auto", "live_auto_confirmed": True, "signal_source": "rules"}
    w = make(cfg, broker=FakeBroker(live=True), decide=None)
    w.store = Store(passed=False)
    with pytest.raises(ValueError, match="passing validation"):
        await w.start()
    w2 = make(cfg, broker=FakeBroker(live=True), decide=None)
    w2.store = Store(passed=True)
    await started(w2)
    assert w2.running


async def test_a_saved_halt_is_honoured_after_restart():
    class Store:
        async def get_risk_state(self):
            return {"halted": True, "reason": "pressed yesterday"}

        async def closed_nets(self, mode):
            return []

        async def set_risk_state(self, *a):
            pass

        async def audit(self, *a):
            pass

    w = make()
    w.store = Store()
    await started(w)
    ok, msg = await w.risk_gate()
    assert not ok and "pressed yesterday" in msg
