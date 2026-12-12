"""Validation gate: metrics, Monte Carlo, walk-forward, verdict."""

import math

from app.trading import backtest, validation
from app.trading.backtest import BacktestConfig

from synthetic import random_walk


def fake_result(daily_nets, trades=None, gross=None):
    days = [f"2026-06-{i + 1:02d}" for i in range(len(daily_nets))]
    trades = trades or [{"net_pnl": n, "gross_pnl": n if gross is None else gross, "charges": 0, "exit_reason": "t",
                         "exit_time": d + "T10:00", "qty": 10, "entry": 100, "exit": 101}
                        for d, n in zip(days, daily_nets) if n]
    return {"trades": trades, "trading_days": days,
            "daily": [{"day": d, "net_pnl": n} for d, n in zip(days, daily_nets) if n],
            "summary": backtest.summarise(trades, 100000), "max_deployed": 1000.0,
            "split": {"first": {"net_pnl": 1}, "last": {"net_pnl": 1}}}


def test_sharpe_sortino_cagr_by_hand():
    nets = [100, -50, 200, 0, 50]            # day 4 has no trade and still counts
    m = validation.metrics(fake_result(nets), 100000)
    rets = [n / 100000 for n in nets]
    mean = sum(rets) / 5
    std = math.sqrt(sum((r - mean) ** 2 for r in rets) / 4)
    assert m["sharpe"] == round(mean / std * math.sqrt(252), 2)
    downside = math.sqrt((0.0005 ** 2) / 5)
    assert m["sortino"] == round(mean / downside * math.sqrt(252), 2)
    assert m["cagr_pct"] == round(100 * ((1 + 300 / 100000) ** (252 / 5) - 1), 2)
    assert m["trading_days"] == 5 and m["return_on_deployed_pct"] == 30.0


def test_profitable_only_before_costs_is_flagged_and_fails():
    r = fake_result([10] * 5)
    for t in r["trades"]:
        t["gross_pnl"], t["net_pnl"] = 10, -5
    r["summary"] = backtest.summarise(r["trades"], 100000)
    v = validation.validate(r, 100000, wf=None, mc=None)
    check = next(c for c in v["checks"] if c["check"] == "Not profitable only before costs")
    assert not check["passed"] and not v["passed"]


def test_monte_carlo_is_reproducible_and_sensible():
    trades = [{"net_pnl": 100}] * 30 + [{"net_pnl": -50}] * 20
    a = validation.monte_carlo(trades, 100000, runs=300)
    b = validation.monte_carlo(trades, 100000, runs=300)
    assert a == b
    assert a["loss_probability_pct"] < 5 and a["net_p5"] < a["net_median"] < a["net_p95"]
    assert validation.monte_carlo([{"net_pnl": 1}] * 3, 1000)["runs"] == 0


def test_all_checks_pass_on_a_clean_result():
    nets = [300, -100] * 60                    # 120 trades, profit factor 3, steady
    r = fake_result(nets)
    wf = {"out_of_sample": {"trades": 40, "net_pnl": 2000}}
    mc = validation.monte_carlo(r["trades"], 100000)
    v = validation.validate(r, 100000, wf, mc)
    assert v["passed"], [c for c in v["checks"] if not c["passed"]]


def test_missing_walk_forward_fails_the_gate():
    r = fake_result([300, -100] * 60)
    v = validation.validate(r, 100000, None, validation.monte_carlo(r["trades"], 100000))
    assert not v["passed"]


def test_walk_forward_trades_only_in_unseen_windows():
    data = {"A": random_walk(days=70, seed=11), "B": random_walk(days=70, seed=12)}
    wf = validation.walk_forward(data, BacktestConfig(), train_days=30, test_days=10, min_train_trades=1)
    assert len(wf["folds"]) == 4 and wf["parameter_sets_tried"] == len(validation.DEFAULT_GRID)
    for f in wf["folds"]:
        assert f["train"][1] < f["test"][0]                       # never tests on its training days
    days = {d["day"] for d in wf["out_of_sample_daily"]}
    first_test = wf["folds"][0]["test"][0]
    assert all(d >= first_test for d in days)                     # nothing from the first training window


def test_entry_days_limits_new_trades():
    data = {"A": random_walk(days=10, seed=2)}
    full = backtest.run(data)
    only = backtest.run(data, entry_days={full["trading_days"][-1]})
    assert all(t["entry_time"][:10] == full["trading_days"][-1] for t in only["trades"])


def test_params_hash_changes_with_params_or_symbols():
    a = validation.params_hash({}, ["TCS", "INFY"])
    assert a == validation.params_hash({"fast": 9}, ["INFY", "TCS"])         # defaults and order do not matter
    assert a != validation.params_hash({"fast": 8}, ["TCS", "INFY"])
    assert a != validation.params_hash({}, ["TCS"])


def test_random_prices_do_not_pass():
    data = {"A": random_walk(days=60, seed=21)}
    r = validation.full_report(data, BacktestConfig(), walk=True, train_days=30, test_days=10)
    assert r["validation"]["passed"] is False and r["params_hash"]
