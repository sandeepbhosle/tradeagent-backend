"""Backtest engine, charges, strategy and the candle cache."""

import asyncio
from datetime import date, datetime, timedelta

from app.trading import backtest, charges, history
from app.trading.backtest import BacktestConfig
from app.trading.rules import IST
from app.trading.strategy import StrategyParams, evaluate, session_vwap

from synthetic import random_walk


def bar(t: datetime, o, h, l, c, v=1000):
    return {"time": t.isoformat(), "open": o, "high": h, "low": l, "close": c, "volume": v}


def day_bars(d: date, rows: list[tuple]) -> list[dict]:
    t = datetime.combine(d, datetime.min.time(), tzinfo=IST).replace(hour=9, minute=15)
    out = []
    for r in rows:
        out.append(bar(t, *r))
        t += timedelta(minutes=5)
    return out


class Always:
    """Stand-in strategy: BUY with a fixed stop distance on one chosen candle time."""
    def __init__(self, at: str, action="BUY", dist=2.0):
        self.at, self.action, self.dist = at, action, dist

    def __call__(self, candles, params=None, entry_price=None):
        last = candles[-1]
        if last["time"].strftime("%H:%M") == self.at:
            e = last["close"]
            sl = e - self.dist if self.action == "BUY" else e + self.dist
            return {"action": self.action, "entry": e, "sl": sl, "target": 0, "reasoning": "test"}
        return {"action": "HOLD"}


def run_with(monkeypatch, strategy, candles, **cfg):
    monkeypatch.setattr(backtest, "evaluate", strategy)
    base = dict(slippage_pct=0.0, capital=100000, risk_per_trade_pct=1.0, max_capital=100000, max_daily_loss=5000)
    base.update(cfg)
    return backtest.run({"X": candles}, BacktestConfig(**base))


# 9:15 ... flat at 100 until the signal at 10:00, then the test's own moves.
def flat(n):
    return [(100, 100.5, 99.5, 100)] * n


def test_entry_is_the_next_open_not_the_signal_close(monkeypatch):
    rows = flat(10) + [(101, 101.2, 100.8, 101)] + flat(40)      # signal on the 10:00 candle (index 9)
    r = run_with(monkeypatch, Always("10:00"), day_bars(date(2026, 6, 1), rows))
    t = r["trades"][0]
    assert t["entry"] == 101.0 and t["entry_time"].endswith("10:05:00+05:30")


def test_stop_counts_first_when_a_candle_hits_both(monkeypatch):
    rows = flat(10) + [(100, 110, 90, 100)] + flat(40)            # entry 100, stop 98, target 104: both hit
    r = run_with(monkeypatch, Always("10:00"), day_bars(date(2026, 6, 1), rows))
    assert r["trades"][0]["exit_reason"] == "stoploss" and r["trades"][0]["exit"] == 98.0


def test_gap_through_the_stop_fills_at_the_open(monkeypatch):
    rows = flat(10) + [(100, 100.2, 99.9, 100)] + [(95, 96, 94, 95)] + flat(40)
    r = run_with(monkeypatch, Always("10:00"), day_bars(date(2026, 6, 1), rows))
    t = r["trades"][0]
    assert t["exit_reason"] == "stoploss" and t["exit"] == 95.0


def test_target_at_reward_risk(monkeypatch):
    rows = flat(10) + [(100, 100.2, 99.9, 100)] + [(100, 104.5, 100, 104)] + flat(40)
    r = run_with(monkeypatch, Always("10:00"), day_bars(date(2026, 6, 1), rows))
    t = r["trades"][0]
    assert t["exit_reason"] == "target" and t["exit"] == 104.0          # 100 + 2.0 x 2
    assert t["qty"] == 500                                             # 1% of 100,000 / 2
    assert t["net_pnl"] == round(t["gross_pnl"] - t["charges"], 2) and t["charges"] > 0


def test_squareoff_closes_at_the_squareoff_candle_open(monkeypatch):
    rows = flat(75)
    r = run_with(monkeypatch, Always("14:00"), day_bars(date(2026, 6, 1), rows))
    t = r["trades"][0]
    assert t["exit_reason"] == "squareoff" and t["exit_time"].endswith("15:10:00+05:30")


def test_no_entries_after_the_last_entry_time(monkeypatch):
    r = run_with(monkeypatch, Always("15:00"), day_bars(date(2026, 6, 1), flat(75)))
    assert r["trades"] == []


def test_daily_loss_limit_stops_the_day(monkeypatch):
    class EveryCandle:
        def __call__(self, candles, params=None, entry_price=None):
            e = candles[-1]["close"]
            return {"action": "BUY", "entry": e, "sl": e - 2, "target": 0, "reasoning": "t"}
    # Each candle opens at 100 and dips to 97: every trade is stopped out.
    rows = [(100, 100.2, 97, 100)] * 75
    r = run_with(monkeypatch, EveryCandle(), day_bars(date(2026, 6, 1), rows), max_daily_loss=2500)
    # 1,000 + charges per loss: the third loss passes 2,500, then no more trades that day.
    assert len(r["trades"]) == 3


def test_drawdown_and_profit_factor():
    s = backtest.summarise([{"net_pnl": n, "gross_pnl": n, "charges": 0, "exit_reason": "x"} for n in (100, -50, -70, 200, -30)], 1000)
    assert s["max_drawdown"] == 120 and s["profit_factor"] == 2.0 and s["win_rate_pct"] == 40.0


def test_charges_estimate_matches_a_hand_calculation():
    # Buy 100 @ 1000, sell 100 @ 1010. Brokerage 0.03% = 30 and 30.3 -> capped at 20 each = 40.
    # Exchange 0.00297% of 201,000 = 5.97; SEBI 0.0001% = 0.20; GST 18% of 46.17 = 8.31
    # STT 0.025% of 101,000 = 25.25; stamp 0.003% of 100,000 = 3.00. Total 82.73.
    assert charges.round_trip(100, 1000, 1010) == 82.73
    # A short trade pays STT on its entry (the sell).
    assert charges.for_trade("SELL", 100, 1010, 1000) == 82.73


def test_session_vwap_restarts_each_day():
    d1 = day_bars(date(2026, 6, 1), [(50, 50, 50, 50)] * 3)
    d2 = day_bars(date(2026, 6, 2), [(100, 100, 100, 100)] * 3)
    assert session_vwap(d1 + d2) == 100


def test_strategy_holds_without_enough_candles():
    assert evaluate(day_bars(date(2026, 6, 1), flat(10)))["action"] == "HOLD"


def test_strategy_params_from_settings():
    p = StrategyParams.from_dict({"reward_risk": "2.5", "fast": 5, "unknown": 1})
    assert p.reward_risk == 2.5 and p.fast == 5


def test_full_run_is_reproducible_and_split():
    data = {"A": random_walk(days=30, seed=3), "B": random_walk(days=30, seed=4)}
    r1, r2 = backtest.run(data), backtest.run(data)
    assert r1["summary"] == r2["summary"]
    assert "first" in r1["split"] and r1["split"]["first"]["trades"] + r1["split"]["last"]["trades"] == r1["summary"]["trades"]
    # No trade ever enters after 15:00 or stays open past 15:10.
    for t in r1["trades"]:
        assert t["entry_time"][11:16] < "15:05" and t["exit_time"][11:16] <= "15:10"


def test_kite_download_is_cached_per_finished_month(tmp_path):
    calls = []

    class Kite:
        def instruments(self, exchange):
            return [{"tradingsymbol": "X", "instrument_token": 7}]

        def historical_data(self, token, start, end, interval):
            calls.append((start.date(), end.date()))
            return [{"date": datetime.combine(start.date(), datetime.min.time(), tzinfo=IST).replace(hour=9, minute=15),
                     "open": 1, "high": 1, "low": 1, "close": 1, "volume": 1}]

    today = date(2026, 12, 12)
    out = asyncio.run(history.from_kite(Kite(), ["X"], date(2026, 10, 1), date(2026, 12, 11), tmp_path, today=today))
    assert len(calls) == 3 and len(out["X"]) == 3
    asyncio.run(history.from_kite(Kite(), ["X"], date(2026, 10, 1), date(2026, 12, 11), tmp_path, today=today))
    assert len(calls) == 4                     # October and November from the cache; December fetched again
    assert (tmp_path / "X" / "2026-10.csv").exists() and not (tmp_path / "X" / "2026-12.csv").exists()


def test_cli_runs_on_csv_files(tmp_path, capsys):
    from app import backtest_cli
    history.write_csv(tmp_path / "in" / "AAA.csv", random_walk(days=10, seed=5))
    code = backtest_cli.main(["--symbols", "AAA", "--from", "2026-06-01", "--to", "2026-06-30",
                              "--csv-dir", str(tmp_path / "in"), "--out", str(tmp_path / "out")])
    assert code == 0 and "Backtest AAA" in capsys.readouterr().out
    assert len(list((tmp_path / "out").glob("*.json"))) == 1
