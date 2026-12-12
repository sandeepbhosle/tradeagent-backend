"""The agent's order flow against a fake broker and a scripted AI."""

import asyncio
from datetime import datetime, timedelta, timezone

import pytest

from app.agents.worker import AgentWorker, validate_config
from app.trading.broker import Broker, Instrument, OrderState

UTC = timezone.utc
OPEN_TIME = datetime(2026, 12, 14, 5, 0, tzinfo=UTC)      # Monday 10:30 IST


class FakeBroker(Broker):
    def __init__(self, live=False, entry_states=None, stop_fails=False, pnl=None):
        self.live = live
        self.calls = []
        self.entry_states = list(entry_states or [OrderState("COMPLETE", 0, 0.0)])
        self.stop_fails = stop_fails
        self.pnl = pnl
        self.states = {}
        self.n = 0

    def _id(self, kind):
        self.n += 1
        return f"{kind}-{self.n}"

    async def instruments(self, symbols):
        out = {}
        for i, s in enumerate(symbols):
            if s == "NIFTY 50":
                out[s] = Instrument(s, 256265, tradable=False)
            elif s != "UNKNOWN":
                out[s] = Instrument(s, 1000 + i, tradable=True)
        return out

    async def place_entry(self, symbol, side, qty, price, tag):
        oid = self._id("entry")
        self.calls.append(("entry", symbol, side, qty, price))
        self.states[oid] = "entry"
        return oid

    async def place_stop(self, symbol, side, qty, trigger, tag):
        self.calls.append(("stop", symbol, side, qty, trigger))
        if self.stop_fails:
            raise RuntimeError("stop rejected")
        oid = self._id("stop")
        self.states[oid] = OrderState("TRIGGER PENDING")
        return oid

    async def exit_market(self, symbol, side, qty, tag):
        self.calls.append(("exit", symbol, side, qty))
        oid = self._id("exit")
        self.states[oid] = OrderState("COMPLETE", qty, 0.0)
        return oid

    async def order(self, order_id):
        st = self.states.get(order_id)
        if st == "entry":
            state = self.entry_states.pop(0) if len(self.entry_states) > 1 else self.entry_states[0]
            return state
        return st or OrderState("UNKNOWN")

    async def cancel(self, order_id):
        self.calls.append(("cancel", order_id))
        if isinstance(self.states.get(order_id), OrderState):
            self.states[order_id].status = "CANCELLED"

    async def day_pnl(self):
        return self.pnl

    candles = None     # set by a test; otherwise 30 flat candles ending at 10:30 IST, plus one still forming

    async def history(self, token, days=5):
        if self.candles is not None:
            return self.candles
        start = OPEN_TIME - timedelta(minutes=5 * 30)
        return [{"time": (start + timedelta(minutes=5 * i)).isoformat(), "open": 100, "high": 101, "low": 99,
                 "close": 100, "volume": 1000} for i in range(31)]


class FakeTicker:
    MODE_QUOTE = "quote"

    def __init__(self, *args):
        self.connected = False

    def connect(self, threaded=False):
        self.connected = True

    def close(self):
        self.connected = False


def scripted(*answers):
    calls = []

    async def decide(prompt):
        calls.append(prompt)
        return dict(answers[min(len(calls), len(answers)) - 1])
    decide.calls = calls
    return decide


BUY = {"action": "BUY", "entry": 100.0, "target": 106.0, "sl": 98.0, "confidence": 80, "reasoning": "test"}


_DEFAULT = object()


def make(config=None, broker=None, decide=_DEFAULT, clock=OPEN_TIME):
    cfg = {"anthropic_key": "k", "kite_api_key": "a", "kite_access_token": "b", "signal_source": "ai",
           "watchlist": ["RELIANCE"], "trade_mode": "paper", "approval_mode": "auto",
           "capital": 25000, "risk_per_trade_pct": 1.0, "max_capital": 25000, "max_daily_loss": 1000,
           "max_positions": 2, "order_poll_seconds": 0, "entry_timeout_seconds": 0}
    cfg.update(config or {})
    return AgentWorker("user-1", cfg, broker=broker or FakeBroker(), decide=scripted(BUY) if decide is _DEFAULT else decide,
                       clock=(lambda: clock), ticker_factory=FakeTicker)


async def started(w):
    await w.start()
    w.scheduler.shutdown(wait=False)
    return w


async def test_quantity_comes_from_the_rule_not_the_ai():
    w = await started(make())
    await w.analyse("RELIANCE")
    entry = [c for c in w.broker.calls if c[0] == "entry"]
    # 1% of 25,000 / (100 - 98) = 125 shares, whatever the AI might have said.
    assert entry == [("entry", "RELIANCE", "BUY", 125, 100.0)]
    assert "Time (IST): 10:30" in w._decide.calls[0]      # India time, not the server's UTC


async def test_no_ai_call_outside_market_hours():
    decide = scripted(BUY)
    w = await started(make(decide=decide, clock=datetime(2026, 12, 14, 3, 40, tzinfo=UTC)))   # 09:10 IST
    await w.analyse("RELIANCE")
    assert decide.calls == [] and w.broker.calls == []


async def test_loss_limit_stops_new_trades_and_the_ai_call():
    decide = scripted(BUY)
    w = await started(make(decide=decide))
    w.risk.realised_pnl = -1200
    await w.analyse("RELIANCE")
    assert decide.calls == [] and w.broker.calls == []


async def test_index_is_watched_but_never_traded():
    w = await started(make({"watchlist": ["NIFTY 50", "RELIANCE", "UNKNOWN"]}))
    assert w.tradable_symbols() == ["RELIANCE"]


async def test_ticks_are_matched_by_instrument_token():
    w = await started(make())
    token = w.instruments["RELIANCE"].token
    # Real Kite ticks carry instrument_token, not tradingsymbol.
    w.handle_ticks([{"instrument_token": token, "last_price": 101.5, "volume_traded": 5000}], ts=1_700_000_000)
    assert w.last_price["RELIANCE"] == 101.5
    assert "RELIANCE" in w.candles


async def test_approval_flow_and_expiry():
    w = await started(make({"approval_mode": "always"}))
    await w.analyse("RELIANCE")
    assert w.broker.calls == [] and len(w.pending) == 1
    ok, _ = await w.approve()
    assert ok and w.broker.calls[0][0] == "entry"
    ok, msg = await w.approve()
    assert not ok


async def test_expired_signal_cannot_be_approved():
    w = await started(make({"approval_mode": "always", "approval_ttl_seconds": 0}))
    await w.analyse("RELIANCE")
    await asyncio.sleep(0.01)
    ok, msg = await w.approve()
    assert not ok and "expired" in msg and w.broker.calls == []


async def test_approval_refused_when_price_moved():
    w = await started(make({"approval_mode": "always"}))
    await w.analyse("RELIANCE")
    w.last_price["RELIANCE"] = 101.0     # 1% away from the 100 entry
    ok, msg = await w.approve()
    assert not ok and "moved" in msg and w.broker.calls == []


async def test_automatic_live_orders_need_confirmation():
    assert any("live_auto_confirmed" in p for p in validate_config({"trade_mode": "live", "approval_mode": "auto", "anthropic_key": "k",
                                                          "kite_api_key": "a", "kite_access_token": "b", "watchlist": ["X"],
                                                          "capital": 1, "max_capital": 1, "max_daily_loss": 1,
                                                          "risk_per_trade_pct": 1, "max_positions": 1,
                                                          "analysis_interval_minutes": 5}))


async def test_live_stop_is_placed_only_after_the_entry_fills():
    broker = FakeBroker(live=True, entry_states=[OrderState("OPEN"), OrderState("OPEN"), OrderState("COMPLETE", 125, 99.9)])
    w = await started(make({"trade_mode": "live", "approval_mode": "always", "kite_api_key": "a", "kite_access_token": "b",
                            "entry_timeout_seconds": 5}, broker=broker))
    await w.analyse("RELIANCE")
    await w.approve()
    assert [c[0] for c in broker.calls] == ["entry"]     # the old code placed the stop straight away
    await asyncio.gather(*w.positions[0].tasks)
    assert [c[0] for c in broker.calls] == ["entry", "stop"]
    assert broker.calls[1] == ("stop", "RELIANCE", "SELL", 125, 98.0)
    assert w.positions[0].status == "open" and w.positions[0].entry == 99.9


async def test_unfilled_live_entry_is_cancelled_and_gets_no_stop():
    broker = FakeBroker(live=True, entry_states=[OrderState("OPEN")])
    w = await started(make({"trade_mode": "live", "approval_mode": "always", "kite_api_key": "a", "kite_access_token": "b"},
                           broker=broker))
    await w.analyse("RELIANCE")
    await w.approve()
    await asyncio.gather(*w.positions[0].tasks)
    kinds = [c[0] for c in broker.calls]
    assert kinds == ["entry", "cancel"] and w.positions[0].status == "cancelled"


async def test_failed_stop_closes_the_position_at_once():
    broker = FakeBroker(live=True, entry_states=[OrderState("COMPLETE", 125, 100.0)], stop_fails=True)
    w = await started(make({"trade_mode": "live", "approval_mode": "always", "kite_api_key": "a", "kite_access_token": "b"},
                           broker=broker))
    await w.analyse("RELIANCE")
    await w.approve()
    await asyncio.gather(*w.positions[0].tasks)
    assert [c[0] for c in broker.calls] == ["entry", "stop", "exit"]
    assert w.positions[0].status == "closed"


async def test_live_loss_limit_uses_the_brokers_pnl():
    decide = scripted(BUY)
    w = await started(make({"trade_mode": "live", "approval_mode": "always", "kite_api_key": "a", "kite_access_token": "b"},
                           broker=FakeBroker(live=True, pnl=-1500), decide=decide))
    await w.analyse("RELIANCE")
    assert decide.calls == []


async def test_paper_stop_hit_books_the_loss_and_blocks_new_trades():
    w = await started(make({"max_daily_loss": 200}))
    await w.analyse("RELIANCE")
    assert w.positions[0].status == "open"
    await w.check_exits("RELIANCE", 97.5)
    assert w.positions[0].status == "closed"
    assert w.risk.realised_pnl < -250.0        # 125 x (98 - 100), plus estimated charges
    ok, why = await w.risk_gate()
    assert not ok and "Daily loss" in why


async def test_squareoff_cancels_the_stop_before_exiting_live():
    broker = FakeBroker(live=True, entry_states=[OrderState("COMPLETE", 125, 100.0)])
    w = await started(make({"trade_mode": "live", "approval_mode": "always", "kite_api_key": "a", "kite_access_token": "b"},
                           broker=broker))
    await w.analyse("RELIANCE")
    await w.approve()
    await asyncio.gather(*w.positions[0].tasks)
    await w.squareoff()
    kinds = [c[0] for c in broker.calls]
    assert kinds == ["entry", "stop", "cancel", "exit"]
    assert w.positions[0].status == "closed"


async def test_wrong_side_stop_from_the_ai_is_rejected():
    bad = {**BUY, "sl": 101.0}
    w = await started(make(decide=scripted(bad)))
    await w.analyse("RELIANCE")
    assert w.broker.calls == []


async def test_max_positions_counts_waiting_approvals():
    w = await started(make({"approval_mode": "always", "max_positions": 1, "watchlist": ["RELIANCE", "TCS"]}))
    await w.analyse("RELIANCE")
    decide_calls = len(w._decide.calls)
    await w.analyse("TCS")
    assert len(w._decide.calls) == decide_calls and len(w.pending) == 1


# ---------------------------------------------------------------- rules mode (step 2)

def crossing_candles(end=OPEN_TIME):
    """Drifting down, then rising gently, cut at the first candle where the rule says BUY
    (EMA9 crosses above EMA21, close above VWAP, RSI within 50-70). The last candle closes at `end`."""
    from app.trading.strategy import evaluate
    closes, price = [], 100.0
    for i in range(82):          # up, a pull-back that stays above VWAP, then up again
        price += 0.1 if i < 40 else -0.15 if i < 52 else (0.2 if (i - 52) % 3 else -0.05)
        closes.append(price)
    for k in range(25, len(closes) + 1):
        start = end - timedelta(minutes=5 * k)
        out, prev = [], closes[0]
        for i, c in enumerate(closes[:k]):
            out.append({"time": (start + timedelta(minutes=5 * i)).isoformat(), "open": prev,
                        "high": max(prev, c) + 0.05, "low": min(prev, c) - 0.05, "close": c, "volume": 1000})
            prev = c
        if evaluate(out)["action"] == "BUY":
            return out
    raise AssertionError("test data never crosses")


async def test_rules_mode_trades_without_any_ai_call():
    broker = FakeBroker()
    broker.candles = crossing_candles()
    w = await started(make({"signal_source": "rules", "anthropic_key": ""}, broker=broker, decide=None))
    assert w._decide is None
    await w.analyse("RELIANCE")
    entries = [c for c in broker.calls if c[0] == "entry"]
    assert len(entries) == 1 and entries[0][2] == "BUY"
    assert "EMA9 crossed above EMA21" in w.last_signal["reasoning"]


async def test_the_candle_still_forming_is_never_used():
    broker = FakeBroker()
    candles = crossing_candles()
    # A forming candle (started at 10:30, now is 10:30) that would undo the crossover.
    candles.append({"time": OPEN_TIME.isoformat(), "open": 98, "high": 98, "low": 80, "close": 80, "volume": 1000})
    broker.candles = candles
    w = await started(make({"signal_source": "rules", "anthropic_key": ""}, broker=broker, decide=None))
    assert len(w.closed_candles(candles)) == len(candles) - 1
    await w.analyse("RELIANCE")
    # The forming candle's crash would have stopped the BUY; it is ignored, so the BUY goes in.
    assert broker.calls[0][:3] == ("entry", "RELIANCE", "BUY")


async def test_rules_hold_is_not_saved_every_five_minutes():
    class Store:
        def __init__(self):
            self.signals = []

        async def add_signal(self, data):
            self.signals.append(data)
            return "s1"

    broker = FakeBroker()     # flat candles: no crossover
    w = make({"signal_source": "rules", "anthropic_key": ""}, broker=broker, decide=None)
    w.store = Store()
    await started(w)
    await w.analyse("RELIANCE")
    assert w.last_signal["action"] == "HOLD" and w.store.signals == []


async def test_paper_close_records_estimated_charges():
    saved = {}

    class Store:
        async def add_signal(self, data):
            return "s1"

        async def update_signal(self, *a, **k):
            pass

        async def add_trade(self, data):
            return "t1"

        async def update_trade(self, trade_id, **changes):
            saved.update(changes)

    w = make()
    w.store = Store()
    await started(w)
    await w.analyse("RELIANCE")
    await w.check_exits("RELIANCE", 106.5)
    assert saved["status"] == "closed" and saved["pnl"] == 750.0 and saved["charges"] > 0
    assert w.risk.realised_pnl == round(750.0 - saved["charges"], 2)


async def test_ai_key_only_needed_in_ai_mode():
    base = {"kite_api_key": "a", "kite_access_token": "b", "watchlist": ["X"], "capital": 1, "max_capital": 1,
            "max_daily_loss": 1, "risk_per_trade_pct": 1, "max_positions": 1, "analysis_interval_minutes": 5,
            "trade_mode": "paper", "approval_mode": "always"}
    assert validate_config({**base, "signal_source": "rules"}) == []
    assert any("Anthropic" in p for p in validate_config({**base, "signal_source": "ai"}))
