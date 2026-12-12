import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from synthetic_daily import business_days, universe_bars, walk  # noqa: E402

from app.us import backtest, costs  # noqa: E402
from app.us.strategy import PortfolioParams, needs_trade, target_weights  # noqa: E402
from app.us.universe import DEFAULT_UNIVERSE, Asset, universe_from  # noqa: E402

A = [Asset("UP", "", "equity"), Asset("DOWN", "", "equity")]


def _prices(n=400):
    up = 100 * np.exp(np.linspace(0, 0.4, n)) * (1 + 0.01 * np.sin(np.arange(n)))
    down = 100 * np.exp(np.linspace(0, -0.4, n)) * (1 + 0.01 * np.sin(np.arange(n)))
    return np.column_stack([up, down])


def test_trend_filter_and_no_leverage():
    w, reasons = target_weights(_prices(), A, PortfolioParams())
    assert w[0] > 0 and w[1] == 0
    assert w.sum() <= 1.0 + 1e-9
    assert reasons[0]["in"] and not reasons[1]["in"]
    assert "trend down" in reasons[1]["why"]


def test_new_etf_waits_for_history():
    p = _prices()
    p[:300, 0] = np.nan
    w, reasons = target_weights(p, A, PortfolioParams())
    assert w[0] == 0 and "only 100 days" in reasons[0]["why"]


def test_caps():
    p = PortfolioParams(target_vol=5.0, max_weight=0.25, group_caps={"equity": 0.2})
    w, _ = target_weights(_prices(), A, p)
    assert w[0] <= 0.2 + 1e-9


def test_vol_target_scales_down():
    calm, _ = target_weights(_prices(), A, PortfolioParams(target_vol=0.01, max_weight=1, group_caps={}))
    full, _ = target_weights(_prices(), A, PortfolioParams(target_vol=5.0, max_weight=1, group_caps={}))
    assert 0 < calm[0] < full[0] <= 1.0


def test_needs_trade():
    assert needs_trade(0.10, 0.0, 0.03)          # exit always
    assert not needs_trade(0.10, 0.12, 0.03)     # inside the band
    assert needs_trade(0.10, 0.14, 0.03)
    assert not needs_trade(0.0, 0.01, 0.03)      # too small to open


def test_costs():
    assert costs.order_cost("BUY", 10, 50) == 1.0                    # minimum commission
    big = costs.order_cost("BUY", 1000, 500)
    assert math.isclose(big, 5.0, rel_tol=1e-6)                       # $0.005 a share
    assert costs.order_cost("SELL", 1000, 500) > big                  # sale fees on top


def test_params_from_dict_ignores_unknown():
    p = PortfolioParams.from_dict({"sma_days": "150", "target_vol": 0.08, "evil": 1})
    assert p.sma_days == 150 and p.target_vol == 0.08
    assert backtest.params_hash(p.to_dict(), ["SPY"]) == backtest.params_hash(p.to_dict(), ["SPY"])
    assert backtest.params_hash(p.to_dict(), ["SPY"]) != backtest.params_hash(p.to_dict(), ["QQQ"])


def test_universe_from():
    u = universe_from(["spy", "IBIT", "XYZ"])
    assert [a.symbol for a in u] == ["SPY", "IBIT", "XYZ"]
    assert u[1].group == "crypto"


def test_simulation_rules():
    bars = universe_bars(years=4, seed=3)
    cfg = backtest.PortfolioConfig(capital=25000)
    days, prices, cash_px = backtest.align(bars, DEFAULT_UNIVERSE)
    start = backtest.first_tradable(prices, cfg.params)
    sim = backtest.simulate(days, prices, cash_px, DEFAULT_UNIVERSE, cfg, start)
    assert sim["final_cash"] >= 0                                    # never borrowed
    assert all(t["shares"] > 0 and float(t["shares"]).is_integer() for t in sim["trades"])
    # trades happen the day AFTER the signal: nothing on the first day
    assert all(t["date"] != sim["days"][0] for t in sim["trades"])
    # crypto ETFs only after they have enough history of their own
    first_ibit = next((t["date"] for t in sim["trades"] if t["symbol"] == "IBIT"), None)
    ibit_start = bars["IBIT"][0]["date"]
    if first_ibit:
        assert days.index(first_ibit) - days.index(ibit_start) > 252


def test_no_lookahead():
    """Changing prices after day t must not change anything decided up to t."""
    bars = universe_bars(years=4, seed=4)
    cfg = backtest.PortfolioConfig()
    d, p, c = backtest.align(bars, DEFAULT_UNIVERSE)
    start = backtest.first_tradable(p, cfg.params)
    cut = start + 200
    a = backtest.simulate(d, p, c, DEFAULT_UNIVERSE, cfg, start, cut)
    p2 = p.copy()
    p2[cut + 1:] *= 3
    b = backtest.simulate(d, p2, c, DEFAULT_UNIVERSE, cfg, start, cut)
    assert a["nav"] == b["nav"] and a["trades"] == b["trades"]


def test_full_report_shape_and_json():
    bars = universe_bars(years=7, seed=1)
    r = backtest.full_report(bars, DEFAULT_UNIVERSE, backtest.PortfolioConfig())
    json.dumps(r)
    assert r["summary"]["max_drawdown_pct"] >= 0
    assert r["benchmark"]["name"].startswith("Buy and hold SPY")
    assert r["walk_forward"]["folds"]
    assert r["monte_carlo"]["runs"] == 1000
    names = [c["check"] for c in r["validation"]["checks"]]
    assert "Walk-forward out of sample" in names and "Costs per year" in names


def test_losing_market_fails_validation():
    days = business_days(__import__("datetime").date(2015, 1, 2), 7 * 252)
    bars = {a.symbol: walk(days, -0.08, 0.25, i) for i, a in enumerate(DEFAULT_UNIVERSE[:5])}
    assets = DEFAULT_UNIVERSE[:5]
    r = backtest.full_report(bars, assets, backtest.PortfolioConfig(), walk=False)
    assert r["validation"]["passed"] is False


def test_short_history_fails():
    bars = universe_bars(years=2, seed=1)
    r = backtest.full_report(bars, DEFAULT_UNIVERSE, backtest.PortfolioConfig(), walk=False)
    v = {c["check"]: c["passed"] for c in r["validation"]["checks"]}
    assert v["Years of history"] is False and r["validation"]["passed"] is False
