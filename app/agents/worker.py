"""
AgentWorker: one per signed-in user.

Every few minutes during market hours it builds 5-minute candles for each stock on
the watchlist, asks Claude for a BUY / SELL / HOLD view, checks the answer against
the rules (India market hours, daily loss limit, open positions, stop/target on the
right side, risk/reward), sizes the trade by rule, and then either waits for the
user's approval (the default, and always for live trading) or paper-trades it.

Order flow (live): LIMIT entry -> wait for the fill -> only then place the SL-M stop
-> exit at the target or the stop -> square-off before the close. A stop that cannot
be placed closes the position at once.
"""

import asyncio
import logging
import time as _time
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Awaitable, Callable, Optional

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.interval import IntervalTrigger

from app.trading import charges as charges_mod
from app.trading import decision as decision_mod
from app.trading import strategy as strategy_mod
from app.trading.risk_engine import RiskEngine
from app.trading.validation import params_hash
from app.trading.broker import DONE, Broker, Instrument, LiveBroker, PaperBroker, opposite
from app.trading.rules import (IST, NO_ENTRY_AFTER, Candle, RiskGuard, ema, market_open, now_ist, parse_hhmm,
                               position_size, rsi, to_ist, trade_pnl, vwap)

logger = logging.getLogger("tradeagent.worker")

CANDLE_SECONDS = 300   # 5-minute candles, the same as the broker's history

DEFAULTS = {
    "signal_source": "rules",           # rules (the backtested strategy) / ai
    "strategy": {},                     # StrategyParams overrides, e.g. {"reward_risk": 2.5}
    "trade_mode": "paper",              # paper / live
    "approval_mode": "always",          # always (manual) / semi / auto: see needs_approval()
    "semi_auto_max_order_value": 10000.0,   # semi: orders up to this value go without approval
    "live_auto_confirmed": False,       # live + semi/auto also needs this AND a passing validation
    "max_portfolio_drawdown_pct": 10.0, # halt new orders at this drawdown from the equity peak
    "max_broker_errors": 3,             # halt new orders after this many broker errors in a row
    "stale_feed_seconds": 60,           # no new entry in a symbol whose live price is older than this
    "claude_model": decision_mod.DEFAULT_MODEL,
    "claude_effort": decision_mod.DEFAULT_EFFORT,
    "capital": 25000.0,                 # the account size the risk % is taken from
    "risk_per_trade_pct": 1.0,          # loss at the stop-loss, as % of capital
    "max_capital": 25000.0,             # most money in one position
    "max_daily_loss": 2500.0,
    "max_positions": 2,
    "min_confidence": 70,
    "min_rr": 1.5,
    "analysis_interval_minutes": 5,
    "squareoff_time": "15:10",
    "last_entry_time": "15:00",
    "approval_ttl_seconds": 180,        # a signal not approved in time expires
    "max_price_drift_pct": 0.3,         # refuse an approval if the price has moved this far from entry
    "entry_timeout_seconds": 180,       # cancel an unfilled entry after this
    "order_poll_seconds": 3,
    "watchlist": [],
}

INDEX_NAMES = {"NIFTY 50", "NIFTY BANK", "NIFTY FIN SERVICE", "NIFTY MIDCAP SELECT", "INDIA VIX", "SENSEX"}


def validate_config(config: dict) -> list[str]:
    """Problems that stop the agent from starting."""
    problems = []
    if config.get("trade_mode") not in ("paper", "live"):
        problems.append("trade_mode must be paper or live")
    if config.get("approval_mode") not in ("always", "semi", "auto"):
        problems.append("approval_mode must be always, semi or auto")
    if config.get("trade_mode") == "live" and config.get("approval_mode") in ("semi", "auto") \
            and not config.get("live_auto_confirmed"):
        problems.append("Automatic live orders need live_auto_confirmed=true (and a passing validation)")
    if config.get("trade_mode") == "live" and config.get("approval_mode") in ("semi", "auto") \
            and config.get("signal_source") == "ai":
        problems.append("Automatic live orders are only allowed for the validated rule, not AI signals")
    if not (config.get("kite_api_key") and config.get("kite_access_token")):
        problems.append("Add the Kite API key and today's access token: prices come from Kite, also for paper trading")
    if config.get("signal_source", "rules") not in ("rules", "ai"):
        problems.append("signal_source must be rules or ai")
    if config.get("signal_source") == "ai" and not config.get("anthropic_key"):
        problems.append("Add an Anthropic API key (or use signal_source=rules)")
    if not config.get("watchlist"):
        problems.append("Add at least one NSE stock to the watchlist (for example RELIANCE)")
    for k in ("capital", "max_capital", "max_daily_loss", "risk_per_trade_pct"):
        if float(config.get(k) or 0) <= 0:
            problems.append(f"{k} must be above 0")
    if float(config.get("risk_per_trade_pct") or 0) > 5:
        problems.append("risk_per_trade_pct above 5% is refused")
    if int(config.get("max_positions") or 0) < 1:
        problems.append("max_positions must be at least 1")
    if int(config.get("analysis_interval_minutes") or 0) not in (1, 2, 3, 5, 10, 15, 30):
        problems.append("analysis_interval_minutes must be 1, 2, 3, 5, 10, 15 or 30")
    return problems


@dataclass
class Position:
    trade_id: str
    signal_id: str
    symbol: str
    side: str
    qty: int
    entry: float
    sl: float
    target: float
    entry_order_id: str
    sl_order_id: Optional[str] = None
    status: str = "entry_placed"        # entry_placed / open / closed / cancelled
    closing: bool = False
    tasks: list = field(default_factory=list)

    @property
    def active(self) -> bool:
        return self.status in ("entry_placed", "open")


class AgentWorker:
    def __init__(self, user_id: str, config: dict, ws_hub=None, *,
                 broker: Optional[Broker] = None,
                 decide: Optional[Callable[[str], Awaitable[dict]]] = None,
                 news: Optional[Callable[[str], Awaitable[str]]] = None,
                 store=None,
                 clock: Callable[[], datetime] = now_ist,
                 ticker_factory=None):
        self.user_id = user_id
        self.config = {**DEFAULTS, **{k: v for k, v in config.items() if v is not None}}
        self.ws_hub = ws_hub
        self.broker = broker
        self._decide = decide
        self._news = news
        self.store = store
        self.clock = clock
        self.ticker_factory = ticker_factory
        self.tag = f"ta{user_id.replace('-', '')[:10]}"     # Kite allows up to 20 characters
        self.risk = RiskGuard(
            max_capital=float(self.config["max_capital"]),
            max_daily_loss=float(self.config["max_daily_loss"]),
            max_positions=int(self.config["max_positions"]),
            min_rr=float(self.config["min_rr"]),
        )
        self.engine = RiskEngine(
            capital=float(self.config["capital"]),
            max_drawdown_pct=float(self.config["max_portfolio_drawdown_pct"]),
            max_broker_errors=int(self.config["max_broker_errors"]),
            stale_after_seconds=float(self.config["stale_feed_seconds"]),
        )
        self.executed_signals: set[str] = set()     # duplicate-order protection
        self.last_entry = parse_hhmm(self.config["last_entry_time"], NO_ENTRY_AFTER)
        self.instruments: dict[str, Instrument] = {}
        self.token_to_symbol: dict[int, str] = {}
        self.candles: dict[str, Candle] = {}
        self.last_price: dict[str, float] = {}
        self.positions: list[Position] = []
        self.pending: dict[str, tuple[dict, float]] = {}     # signal_id -> (signal, created monotonic)
        self.last_signal: Optional[dict] = None
        self.running = False
        self.scheduler: Optional[AsyncIOScheduler] = None
        self.ticker = None
        self.loop: Optional[asyncio.AbstractEventLoop] = None
        self._analysis_lock = asyncio.Lock()

    # ------------------------------------------------------------------ helpers

    @property
    def live(self) -> bool:
        return self.config["trade_mode"] == "live"

    async def emit(self, event: str, data: dict):
        if self.ws_hub:
            await self.ws_hub.send(self.user_id, {"event": event, "data": data})

    async def step(self, kind: str, label: str, text: str):
        await self.emit("reasoning_step", {"type": kind, "label": label, "text": text, "ts": self.clock().isoformat()})

    async def _save(self, method: str, *args, **kwargs):
        """Saving history must never stop trading: log and carry on."""
        if not self.store:
            return None
        try:
            return await getattr(self.store, method)(*args, **kwargs)
        except Exception as e:
            logger.error(f"[{self.user_id}] could not save ({method}): {e}")
            return None

    # ---------------------------------------------------------------- lifecycle

    async def start(self):
        problems = validate_config(self.config)
        if problems:
            await self.emit("agent_error", {"problems": problems})
            raise ValueError("; ".join(problems))
        self.loop = asyncio.get_running_loop()
        self.risk.roll_day(self.clock())
        mode = "live" if self.live else "paper"
        if self.store:
            state = await self._save("get_risk_state")
            if state and state.get("halted"):
                self.engine.halted, self.engine.reason = True, state.get("reason", "")
            self.engine.load_equity(await self._save("closed_nets", mode) or [])

            async def persist(halted: bool, reason: str):
                await self._save("set_risk_state", halted, reason)
            self.engine.persist = persist
        if self.live and self.config["approval_mode"] in ("semi", "auto"):
            h = params_hash(self.config["strategy"], self.config["watchlist"])
            if not await self._save("validation_passed", h):
                msg = ("Automatic live orders need a passing validation for exactly this strategy and watchlist "
                       f"(id {h}). Run POST /api/backtest with walk_forward on, or use approval_mode=always.")
                await self.emit("agent_error", {"problems": [msg]})
                raise ValueError(msg)
        if self.broker is None:
            self.broker = self._make_broker()
        if self._decide is None and self.config["signal_source"] == "ai":
            self._decide = self._make_decider()

        await self._load_instruments()
        self._start_ticker()

        self.scheduler = AsyncIOScheduler(timezone=IST)
        interval = int(self.config["analysis_interval_minutes"])
        # A few seconds after each candle closes, so the broker's history includes it.
        self.scheduler.add_job(self.run_analysis, CronTrigger(day_of_week="mon-fri", hour="9-15", minute=f"*/{interval}",
                                                              second=5, timezone=IST),
                               id=f"analysis_{self.user_id}", max_instances=1, coalesce=True)
        self.scheduler.add_job(self.daily_summary, CronTrigger(day_of_week="mon-fri", hour=15, minute=35, timezone=IST),
                               id=f"summary_{self.user_id}")
        sq = parse_hhmm(self.config["squareoff_time"], parse_hhmm("15:10", NO_ENTRY_AFTER))
        self.scheduler.add_job(self.squareoff, CronTrigger(day_of_week="mon-fri", hour=sq.hour, minute=sq.minute, timezone=IST),
                               id=f"squareoff_{self.user_id}")
        if self.live:
            self.scheduler.add_job(self.reconcile, IntervalTrigger(seconds=20), id=f"reconcile_{self.user_id}", max_instances=1)
        self.scheduler.start()
        self.running = True
        await self._audit("agent_started", {"mode": mode, "approval": self.config["approval_mode"],
                                            "source": self.config["signal_source"], "watchlist": self.config["watchlist"],
                                            "strategy": self.config["strategy"], "halted": self.engine.halted})
        await self.emit("agent_started", {
            "message": "Agent running", "interval_minutes": interval, "mode": self.config["trade_mode"],
            "approval": self.config["approval_mode"],
            "watching": [s for s, i in self.instruments.items() if i.tradable],
            "not_tradable": [s for s in self.config["watchlist"] if s not in self.tradable_symbols()],
        })

    async def stop(self):
        self.running = False
        if self.scheduler:
            self.scheduler.shutdown(wait=False)
        if self.ticker:
            try:
                self.ticker.close()
            except Exception:
                pass
        for p in self.positions:
            for t in p.tasks:
                t.cancel()
        await self.emit("agent_stopped", {
            "message": "Agent stopped",
            "open_positions": [p.symbol for p in self.positions if p.active],
        })

    def _make_broker(self) -> Broker:
        kite_live = None
        if self.config.get("kite_api_key") and self.config.get("kite_access_token"):
            from kiteconnect import KiteConnect
            kite = KiteConnect(api_key=self.config["kite_api_key"])
            kite.set_access_token(self.config["kite_access_token"])
            kite_live = LiveBroker(kite)
        if self.live:
            return kite_live
        return PaperBroker(kite_live)

    def _make_decider(self):
        import anthropic
        client = anthropic.AsyncAnthropic(api_key=self.config["anthropic_key"])
        system_prompt = self.config.get("system_prompt") or decision_mod.DEFAULT_SYSTEM_PROMPT

        async def decide(prompt: str) -> dict:
            return await decision_mod.decide(client, model=self.config["claude_model"], effort=self.config["claude_effort"],
                                             system_prompt=system_prompt, prompt=prompt)
        return decide

    async def _load_instruments(self):
        symbols = [s.upper().strip() for s in self.config["watchlist"]]
        try:
            self.instruments = await self.broker.instruments(symbols)
        except Exception as e:
            logger.warning(f"[{self.user_id}] instrument lookup failed: {e}")
            self.instruments = {}
        for s in symbols:
            if s in INDEX_NAMES and s in self.instruments:
                self.instruments[s].tradable = False
        self.token_to_symbol = {i.token: s for s, i in self.instruments.items()}
        for s in symbols:
            if s not in self.instruments:
                await self.step("warn", "WATCHLIST", f"{s} was not found on NSE and is skipped.")
            elif not self.instruments[s].tradable:
                await self.step("warn", "WATCHLIST", f"{s} is an index: it can be watched but not traded.")

    def tradable_symbols(self) -> list[str]:
        return [s for s, i in self.instruments.items() if i.tradable]

    def _start_ticker(self):
        if not (self.config.get("kite_api_key") and self.config.get("kite_access_token")) or not self.token_to_symbol:
            return
        factory = self.ticker_factory
        if factory is None:
            from kiteconnect import KiteTicker
            factory = KiteTicker
        self.ticker = factory(self.config["kite_api_key"], self.config["kite_access_token"])
        tokens = list(self.token_to_symbol)

        def on_connect(ws, response):
            ws.subscribe(tokens)
            ws.set_mode(ws.MODE_QUOTE, tokens)

        def on_ticks(ws, ticks):
            # Called on the ticker's own thread: hand the ticks to the event loop.
            self.loop.call_soon_threadsafe(self.handle_ticks, ticks)

        def on_error(ws, code, reason):
            logger.error(f"[{self.user_id}] ticker error {code}: {reason}")

        self.ticker.on_connect = on_connect
        self.ticker.on_ticks = on_ticks
        self.ticker.on_error = on_error
        self.ticker.connect(threaded=True)
        self.engine.feed_started_now()

    # -------------------------------------------------------------------- ticks

    def handle_ticks(self, ticks: list, ts: Optional[float] = None):
        ts = _time.time() if ts is None else ts
        for tick in ticks:
            sym = self.token_to_symbol.get(tick.get("instrument_token"))
            price = tick.get("last_price")
            if not sym or not price:
                continue
            self.candles.setdefault(sym, Candle(CANDLE_SECONDS)).tick(float(price), int(tick.get("volume_traded") or 0), ts)
            self.last_price[sym] = float(price)
            self.engine.tick(sym)
            if any(p.symbol == sym and p.status == "open" for p in self.positions):
                asyncio.ensure_future(self.check_exits(sym, float(price)))
        self._mark_to_market()

    def _mark_to_market(self):
        self.risk.unrealised_pnl = sum(
            trade_pnl(p.side, p.qty, p.entry, self.last_price.get(p.symbol, p.entry))
            for p in self.positions if p.status == "open")

    # ----------------------------------------------------------------- analysis

    async def run_analysis(self):
        if not self.running or self._analysis_lock.locked():
            return
        async with self._analysis_lock:
            for sym in self.tradable_symbols():
                try:
                    await self.analyse(sym)
                except Exception as e:
                    logger.exception(f"[{self.user_id}] analysis of {sym} failed")
                    await self.step("warn", "ERROR", f"{sym}: analysis failed ({type(e).__name__}).")

    async def risk_gate(self) -> tuple[bool, str]:
        now = self.clock()
        self.risk.roll_day(now)
        ok, why = self.engine.gate()
        if not ok:
            return False, why
        if self.live:
            try:
                pnl = await self.broker.day_pnl()
            except Exception as e:
                return False, f"Could not read today's P&L from the broker ({type(e).__name__}); no new trades"
            if pnl is not None:
                # The broker's figure includes open positions and anything traded by hand.
                self.risk.realised_pnl, self.risk.unrealised_pnl = pnl, 0.0
        self.risk.open_positions = sum(1 for p in self.positions if p.active) + len(self.pending)
        return self.risk.can_open(now, self.last_entry)

    async def analyse(self, symbol: str):
        if not market_open(self.clock()):
            return
        if any(p.symbol == symbol and p.active for p in self.positions) or \
                any(s["symbol"] == symbol for s, _ in self.pending.values()):
            return   # one position (or waiting approval) per symbol
        ok, why = await self.risk_gate()
        if not ok:
            await self.step("warn", "RISK", f"{symbol}: {why}")
            return   # no AI call when no trade could be taken
        if self.engine.stale(symbol):
            await self.step("warn", "DATA", f"{symbol}: live price feed is stale; no new entry.")
            return

        try:
            candles = self.closed_candles(await self.broker.history(self.instruments[symbol].token))
        except Exception as e:
            logger.warning(f"[{self.user_id}] history for {symbol} failed: {e}")
            candles = []
        if len(candles) < 12:
            await self.step("warn", "DATA", f"{symbol}: not enough candles yet.")
            return

        rules = self.config["signal_source"] == "rules"
        if rules:
            # The same function the backtest runs. Entry at the current price (the backtest uses the next open).
            d = strategy_mod.evaluate(candles, strategy_mod.StrategyParams.from_dict(self.config["strategy"]),
                                      entry_price=self.last_price.get(symbol))
        else:
            closes = [c["close"] for c in candles[-50:]]
            indicators = {"ema9": ema(closes, 9), "ema21": ema(closes, 21), "vwap": vwap(candles[-50:]), "rsi": rsi(closes)}
            news = await self._news(symbol) if self._news else "No news feed configured."
            prompt = decision_mod.build_prompt(symbol, to_ist(self.clock()).strftime("%H:%M"), candles[-50:], indicators, news)
            await self.step("think", "AI", f"{symbol}: asking for a view")
            d = await self._decide(prompt)

        signal = {k: d[k] for k in ("action", "entry", "target", "sl", "confidence", "reasoning")}
        signal.update({"symbol": symbol, "qty": 0, "source": self.config["signal_source"], "created_at": self.clock().isoformat()})
        self.last_signal = signal
        if d["action"] == "HOLD":
            signal["status"] = "hold"
            if not rules:          # the AI's reasoning is worth keeping; the rule's "no crossover" every 5 minutes is not
                signal["id"] = await self._save("add_signal", signal)
            await self.emit("signal", signal)
            await self.step("decide", "HOLD", f"{symbol}: {d['reasoning']}")
            return

        signal["qty"] = position_size(d["entry"], d["sl"], float(self.config["capital"]),
                                      float(self.config["risk_per_trade_pct"]), float(self.config["max_capital"]))
        status, note = self._screen(signal)
        signal["status"], signal["status_note"] = status, note
        signal["id"] = await self._save("add_signal", signal) or f"local-{len(self.pending)}-{_time.time_ns()}"
        await self.emit("signal", signal)
        if status != "ok":
            await self.step("warn", "FILTER", f"{symbol} {d['action']}: {note}")
            return

        await self._audit("signal", {k: signal.get(k) for k in ("id", "symbol", "action", "entry", "sl", "target", "qty", "source", "reasoning")})
        if self.needs_approval(signal):
            self.pending[signal["id"]] = (signal, _time.monotonic())
            await self._save("update_signal", signal["id"], status="pending")
            await self.emit("awaiting_approval", {**signal, "expires_in": int(self.config["approval_ttl_seconds"])})
            await self.step("exec", "APPROVE", f"{symbol} {d['action']} x{signal['qty']}: waiting for your approval.")
            return
        await self.open_position(signal)

    def needs_approval(self, signal: dict) -> bool:
        """always: every order. semi: orders above semi_auto_max_order_value. auto: none.
        (Live semi/auto were already checked at start: confirmed and validated.)"""
        mode = self.config["approval_mode"]
        if mode == "always":
            return True
        if mode == "semi":
            return signal["qty"] * signal["entry"] > float(self.config["semi_auto_max_order_value"])
        return False

    def _screen(self, signal: dict) -> tuple[str, str]:
        if signal["confidence"] < int(self.config["min_confidence"]):
            return "skipped", f"Confidence {signal['confidence']}% below {self.config['min_confidence']}%"
        ok, why = self.risk.check_levels(signal["action"], signal["entry"], signal["target"], signal["sl"])
        if not ok:
            return "rejected", why
        if signal["qty"] < 1:
            return "rejected", "Stop-loss too far for the risk per trade (size works out to 0 shares)"
        return "ok", ""

    # ---------------------------------------------------------------- approvals

    async def approve(self, signal_id: Optional[str] = None) -> tuple[bool, str]:
        if not signal_id:
            if not self.pending:
                return False, "Nothing is waiting for approval"
            signal_id = max(self.pending, key=lambda k: self.pending[k][1])   # the newest
        item = self.pending.pop(signal_id, None)
        if not item:
            return False, "That signal is no longer waiting (expired, rejected or already done)"
        signal, created = item
        if _time.monotonic() - created > int(self.config["approval_ttl_seconds"]):
            await self._save("update_signal", signal_id, status="expired")
            return False, "This signal expired; wait for the next one"
        ok, why = await self.risk_gate()
        if not ok:
            await self._save("update_signal", signal_id, status="rejected", status_note=why)
            return False, why
        price = self.last_price.get(signal["symbol"])
        if price:
            drift = abs(price - signal["entry"]) / signal["entry"] * 100
            if drift > float(self.config["max_price_drift_pct"]):
                note = f"Price moved {drift:.2f}% from the entry (₹{price:,.2f} vs ₹{signal['entry']:,.2f})"
                await self._save("update_signal", signal_id, status="rejected", status_note=note)
                return False, note
        await self._audit("approved", {"signal_id": signal_id, "symbol": signal["symbol"]})
        await self.open_position(signal)
        return True, "Order placed" if self.live else "Paper trade opened"

    async def reject(self, signal_id: str) -> bool:
        if self.pending.pop(signal_id, None):
            await self._save("update_signal", signal_id, status="rejected", status_note="Rejected by you")
            await self._audit("rejected", {"signal_id": signal_id})
            return True
        return False

    # ------------------------------------------------------------------- orders

    async def open_position(self, signal: dict):
        side, sym, qty = signal["action"], signal["symbol"], int(signal["qty"])
        if signal["id"] in self.executed_signals:
            logger.warning(f"[{self.user_id}] signal {signal['id']} already executed; not placing it again")
            return
        ok, why = self.engine.gate()        # the kill switch may have been pressed while it waited
        if not ok:
            await self._save("update_signal", signal["id"], status="rejected", status_note=why)
            return
        self.executed_signals.add(signal["id"])
        try:
            order_id = await self.broker.place_entry(sym, side, qty, signal["entry"], self.tag)
        except Exception as e:
            await self.engine.broker_error(f"entry order: {e}")
            await self._save("update_signal", signal["id"], status="rejected", status_note=f"Entry order failed: {e}")
            await self.step("warn", "ORDER", f"{sym}: entry order failed ({e})")
            await self._audit("order_failed", {"signal_id": signal["id"], "symbol": sym, "error": str(e)})
            return
        self.engine.broker_ok()
        await self._audit("order_placed", {"signal_id": signal["id"], "symbol": sym, "side": side, "qty": qty,
                                           "price": signal["entry"], "order_id": order_id, "kind": "entry"})
        mode = "live" if self.live else "paper"
        trade_id = await self._save("add_trade", {
            "signal_id": signal["id"], "mode": mode, "symbol": sym, "side": side, "qty": qty,
            "entry_price": signal["entry"], "sl": signal["sl"], "target": signal["target"],
            "entry_order_id": order_id, "status": "entry_placed"}) or f"local-{order_id}"
        pos = Position(trade_id, signal["id"], sym, side, qty, signal["entry"], signal["sl"], signal["target"], order_id)
        self.positions.append(pos)
        await self._save("update_signal", signal["id"], status="executed", executed=True)
        await self.step("exec", mode.upper(), f"{side} {sym} x{qty} @ ₹{signal['entry']:,.2f}: entry order {order_id}")
        if self.live:
            pos.tasks.append(asyncio.ensure_future(self.watch_entry(pos)))
        else:
            await self.on_filled(pos, signal["entry"], qty)

    async def watch_entry(self, pos: Position):
        """Live: wait for the entry to fill, then (and only then) place the stop."""
        deadline = _time.monotonic() + int(self.config["entry_timeout_seconds"])
        poll = float(self.config["order_poll_seconds"])
        while True:
            try:
                st = await self.broker.order(pos.entry_order_id)
            except Exception as e:
                await self.engine.broker_error(f"order status: {e}")
                if _time.monotonic() >= deadline or not self.running:
                    break
                await asyncio.sleep(poll)
                continue
            if st.status == "COMPLETE":
                return await self.on_filled(pos, st.avg_price or pos.entry, st.filled_qty or pos.qty)
            if st.status in ("CANCELLED", "REJECTED"):
                if st.filled_qty:
                    return await self.on_filled(pos, st.avg_price or pos.entry, st.filled_qty)
                return await self.cancelled(pos, f"Entry {st.status.lower()}: {st.note}".strip(": "))
            if _time.monotonic() >= deadline or not self.running:
                break
            await asyncio.sleep(poll)
        try:
            await self.broker.cancel(pos.entry_order_id)
        except Exception as e:
            logger.warning(f"[{self.user_id}] cancel of unfilled entry failed: {e}")
        st = await self.broker.order(pos.entry_order_id)
        if st.filled_qty:
            return await self.on_filled(pos, st.avg_price or pos.entry, st.filled_qty)
        return await self.cancelled(pos, "Entry not filled in time; cancelled")

    async def on_filled(self, pos: Position, price: float, qty: int):
        pos.entry, pos.qty = float(price), int(qty)
        try:
            pos.sl_order_id = await self.broker.place_stop(pos.symbol, opposite(pos.side), pos.qty, pos.sl, self.tag)
        except Exception as e:
            # Never sit in a position without a stop: get out at once.
            await self.step("warn", "STOP", f"{pos.symbol}: stop-loss order failed ({e}); closing the position now.")
            pos.status = "open"
            await self.exit_position(pos, "stop_failed")
            return
        pos.status = "open"
        await self._save("update_trade", pos.trade_id, status="open", entry_price=pos.entry, qty=pos.qty, sl_order_id=pos.sl_order_id)
        await self._audit("filled", {"trade_id": pos.trade_id, "symbol": pos.symbol, "price": pos.entry, "qty": pos.qty,
                                     "stop_order_id": pos.sl_order_id, "stop": pos.sl})
        await self.emit("trade_executed", {"trade_id": pos.trade_id, "symbol": pos.symbol, "side": pos.side, "qty": pos.qty,
                                           "entry": pos.entry, "sl": pos.sl, "target": pos.target,
                                           "mode": "live" if self.live else "paper"})

    async def cancelled(self, pos: Position, note: str):
        pos.status = "cancelled"
        await self._save("update_trade", pos.trade_id, status="cancelled", exit_reason=note)
        await self.step("warn", "ORDER", f"{pos.symbol}: {note}")

    async def check_exits(self, symbol: str, price: float):
        for pos in [p for p in self.positions if p.symbol == symbol and p.status == "open" and not p.closing]:
            long = pos.side == "BUY"
            hit_target = price >= pos.target if long else price <= pos.target
            hit_stop = price <= pos.sl if long else price >= pos.sl
            if self.live:
                # The broker's SL-M order handles the stop (reconcile() sees it); we exit at the target.
                if hit_target:
                    await self.exit_position(pos, "target")
            elif hit_stop:
                await self.close(pos, pos.sl, "stoploss")
            elif hit_target:
                await self.close(pos, pos.target, "target")

    async def exit_position(self, pos: Position, reason: str):
        if pos.closing or pos.status != "open":
            return
        pos.closing = True
        if not self.live:
            await self.close(pos, self.last_price.get(pos.symbol, pos.entry), reason)
            return
        if pos.sl_order_id:
            st = await self.broker.order(pos.sl_order_id)
            if st.status == "COMPLETE":          # the stop already took us out
                await self.close(pos, st.avg_price or pos.sl, "stoploss")
                return
            try:
                await self.broker.cancel(pos.sl_order_id)
            except Exception as e:
                logger.warning(f"[{self.user_id}] stop cancel failed: {e}")
                st = await self.broker.order(pos.sl_order_id)
                if st.status == "COMPLETE":
                    await self.close(pos, st.avg_price or pos.sl, "stoploss")
                    return
        try:
            exit_id = await self.broker.exit_market(pos.symbol, opposite(pos.side), pos.qty, self.tag)
        except Exception as e:
            pos.closing = False
            await self.step("warn", "EXIT", f"{pos.symbol}: EXIT ORDER FAILED ({e}). Close it in Kite now.")
            await self.emit("exit_failed", {"trade_id": pos.trade_id, "symbol": pos.symbol, "error": str(e)})
            return
        price = self.last_price.get(pos.symbol, pos.entry)
        for _ in range(5):
            st = await self.broker.order(exit_id)
            if st.status == "COMPLETE":
                price = st.avg_price or price
                break
            await asyncio.sleep(float(self.config["order_poll_seconds"]))
        await self.close(pos, price, reason)

    async def close(self, pos: Position, price: float, reason: str):
        if pos.status != "open":
            return
        pnl = trade_pnl(pos.side, pos.qty, pos.entry, price)
        cost = charges_mod.for_trade(pos.side, pos.qty, pos.entry, price)
        pos.status = "closed"
        if not self.live:
            self.risk.realised_pnl += pnl - cost       # paper: the same charges the backtest takes
        self._mark_to_market()
        await self._save("update_trade", pos.trade_id, status="closed", exit_price=price, exit_reason=reason,
                         pnl=pnl, charges=cost)
        await self._audit("closed", {"trade_id": pos.trade_id, "symbol": pos.symbol, "exit": price, "reason": reason,
                                     "pnl": pnl, "charges": cost})
        await self.engine.trade_closed(pnl - cost)
        await self.emit("trade_closed", {"trade_id": pos.trade_id, "symbol": pos.symbol, "exit": price, "reason": reason,
                                         "pnl": pnl, "charges": cost, "net_pnl": round(pnl - cost, 2)})
        await self.step("exec", "CLOSED", f"{pos.symbol} closed at ₹{price:,.2f} ({reason}): "
                                          f"P&L ₹{pnl:,.2f}, charges ₹{cost:,.2f} (estimate)")

    async def reconcile(self):
        """Live: notice stops that the broker filled."""
        for pos in [p for p in self.positions if p.status == "open" and p.sl_order_id and not p.closing]:
            try:
                st = await self.broker.order(pos.sl_order_id)
            except Exception as e:
                logger.warning(f"[{self.user_id}] reconcile failed: {e}")
                continue
            if st.status == "COMPLETE":
                await self.close(pos, st.avg_price or pos.sl, "stoploss")
            elif st.status in ("CANCELLED", "REJECTED"):
                await self.step("warn", "STOP", f"{pos.symbol}: the stop-loss order was {st.status.lower()}; closing the position.")
                pos.sl_order_id = None
                await self.exit_position(pos, "stop_lost")

    async def squareoff(self):
        """Close everything this agent opened. Positions you opened yourself in Kite are left alone."""
        for sid in list(self.pending):
            self.pending.pop(sid, None)
            await self._save("update_signal", sid, status="expired", status_note="Square-off time")
        for pos in list(self.positions):
            if pos.status == "entry_placed":
                for t in pos.tasks:
                    t.cancel()
                try:
                    await self.broker.cancel(pos.entry_order_id)
                except Exception:
                    pass
                st = await self.broker.order(pos.entry_order_id)
                if st.filled_qty:
                    pos.entry, pos.qty, pos.status = st.avg_price or pos.entry, st.filled_qty, "open"
                else:
                    await self.cancelled(pos, "Square-off time: unfilled entry cancelled")
                    continue
            if pos.status == "open":
                await self.exit_position(pos, "squareoff")
        await self.step("exec", "SQUAREOFF", "Square-off done.")

    async def _audit(self, kind: str, payload: dict):
        await self._save("audit", kind, payload)

    async def kill(self, reason: str = "Kill switch", flatten: bool = False):
        """Stops new orders now (and after restarts), drops waiting approvals, cancels unfilled
        entries; with flatten=True also closes this agent's open positions."""
        await self.engine.halt(reason)
        await self._audit("kill_switch", {"reason": reason, "flatten": flatten})
        for sid in list(self.pending):
            self.pending.pop(sid, None)
            await self._save("update_signal", sid, status="expired", status_note="Kill switch")
        for pos in list(self.positions):
            if pos.status == "entry_placed":
                for t in pos.tasks:
                    t.cancel()
                try:
                    await self.broker.cancel(pos.entry_order_id)
                except Exception as e:
                    logger.warning(f"[{self.user_id}] cancel on kill failed: {e}")
                try:
                    st = await self.broker.order(pos.entry_order_id)
                except Exception:
                    st = None
                if st and st.filled_qty:
                    pos.entry, pos.qty, pos.status = st.avg_price or pos.entry, st.filled_qty, "open"
                    if not pos.sl_order_id:
                        await self.on_filled(pos, pos.entry, pos.qty)   # never leave a fill without a stop
                else:
                    await self.cancelled(pos, "Kill switch: unfilled entry cancelled")
            if flatten and pos.status == "open":
                await self.exit_position(pos, "kill_switch")
        await self.emit("risk_halted", self.engine.status())
        await self.step("warn", "KILL", f"Trading halted: {reason}")

    async def resume(self):
        await self.engine.resume()
        await self._audit("resumed", {})
        await self.emit("risk_resumed", self.engine.status())

    def closed_candles(self, candles: list[dict]) -> list[dict]:
        """Drops the candle that is still forming: the backtest only ever sees closed candles."""
        now = self.clock()
        out = []
        for c in candles:
            t = c["time"] if isinstance(c["time"], datetime) else datetime.fromisoformat(str(c["time"]))
            if to_ist(t) + timedelta(seconds=CANDLE_SECONDS) <= to_ist(now):
                out.append(c)
        return out

    async def daily_summary(self):
        if not self.store:
            return
        try:
            from app.trading.journal import day_summary
            summary = await day_summary(self.user_id, to_ist(self.clock()).date())
        except Exception as e:
            logger.warning(f"[{self.user_id}] daily summary failed: {e}")
            return
        await self.emit("daily_summary", summary)

    # ---------------------------------------------------------------- dashboard

    def status(self) -> dict:
        return {
            "running": self.running,
            "mode": self.config["trade_mode"],
            "last_signal": self.last_signal,
            "pending": [{**s, "age_seconds": int(_time.monotonic() - t)} for s, t in self.pending.values()],
            "open_positions": [{"trade_id": p.trade_id, "symbol": p.symbol, "side": p.side, "qty": p.qty,
                                "entry": p.entry, "sl": p.sl, "target": p.target, "status": p.status}
                               for p in self.positions if p.active],
            "pnl_today": round(self.risk.realised_pnl + self.risk.unrealised_pnl, 2),
            "trades_today": sum(1 for p in self.positions if p.status in ("open", "closed")),
            "approval_mode": self.config["approval_mode"],
            "risk": self.engine.status(),
        }
