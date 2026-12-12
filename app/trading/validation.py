"""
The validation gate (master prompt, section 6): full metrics, walk-forward out-of-sample
test, Monte Carlo, and a pass/fail verdict. A strategy (exact parameters + symbols) may only
run fully automatic in live mode after a passing validation.
"""

import hashlib
import json
import math
import random
from dataclasses import asdict, dataclass, replace
from typing import Optional

from app.trading import backtest
from app.trading.strategy import StrategyParams

TRADING_DAYS_PER_YEAR = 252


@dataclass
class Thresholds:
    min_trades: int = 100
    min_profit_factor: float = 1.2
    max_drawdown_pct: float = 15.0
    min_sharpe: float = 1.0
    max_loss_probability_pct: float = 20.0   # Monte Carlo
    require_both_halves: bool = True
    require_walk_forward: bool = True

    @classmethod
    def from_dict(cls, d: dict | None) -> "Thresholds":
        names = set(cls.__dataclass_fields__)
        return cls(**{k: v for k, v in (d or {}).items() if k in names})


def params_hash(params: dict, symbols: list[str]) -> str:
    """Identifies exactly what was validated: any parameter or symbol change gives a new hash."""
    blob = json.dumps({"params": StrategyParams.from_dict(params).to_dict(), "symbols": sorted(symbols)}, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


# ---------------------------------------------------------------------------
# Metrics
# ---------------------------------------------------------------------------

def metrics(result: dict, capital: float) -> dict:
    """Everything section 8 asks for, from a backtest result. Days without trades count as 0."""
    trades = result["trades"]
    days = result.get("trading_days") or sorted({t["exit_time"][:10] for t in trades})
    by_day = {d["day"]: d["net_pnl"] for d in result.get("daily", [])}
    rets = [by_day.get(d, 0.0) / capital for d in days] if capital else []
    n = len(rets)
    mean = sum(rets) / n if n else 0.0
    std = math.sqrt(sum((r - mean) ** 2 for r in rets) / (n - 1)) if n > 1 else 0.0
    downside = math.sqrt(sum(min(r, 0.0) ** 2 for r in rets) / n) if n else 0.0
    net = sum(t["net_pnl"] for t in trades)
    years = n / TRADING_DAYS_PER_YEAR if n else 0.0
    growth = 1 + net / capital if capital else 0.0
    turnover = sum(t["qty"] * (t["entry"] + t["exit"]) for t in trades)
    max_deployed = result.get("max_deployed") or 0.0
    s = result["summary"]
    return {
        **s,
        "trading_days": n,
        "sharpe": round(mean / std * math.sqrt(TRADING_DAYS_PER_YEAR), 2) if std > 0 else None,
        "sortino": round(mean / downside * math.sqrt(TRADING_DAYS_PER_YEAR), 2) if downside > 0 else None,
        "cagr_pct": round(100 * (growth ** (1 / years) - 1), 2) if years > 0 and growth > 0 else None,
        "turnover": round(turnover, 2),
        "turnover_x_capital": round(turnover / capital, 1) if capital else None,
        "cost_per_trade": round(s["charges"] / s["trades"], 2) if s["trades"] else 0.0,
        "max_deployed": round(max_deployed, 2),
        "return_on_deployed_pct": round(100 * net / max_deployed, 2) if max_deployed else None,
        "profitable_before_costs_only": s["gross_pnl"] > 0 >= s["net_pnl"],
    }


# ---------------------------------------------------------------------------
# Monte Carlo
# ---------------------------------------------------------------------------

def monte_carlo(trades: list[dict], capital: float, runs: int = 1000, seed: int = 7) -> dict:
    """Resample the trades (with replacement) to see how much luck is in the result."""
    nets = [t["net_pnl"] for t in trades]
    if len(nets) < 10:
        return {"runs": 0, "note": "Too few trades"}
    rng = random.Random(seed)
    totals, drawdowns = [], []
    for _ in range(runs):
        eq = peak = dd = 0.0
        for _ in range(len(nets)):
            eq += rng.choice(nets)
            peak = max(peak, eq)
            dd = max(dd, peak - eq)
        totals.append(eq)
        drawdowns.append(dd)
    totals.sort()
    drawdowns.sort()

    def pct(xs, p):
        return round(xs[min(len(xs) - 1, int(p / 100 * len(xs)))], 2)
    return {
        "runs": runs,
        "loss_probability_pct": round(100 * sum(1 for t in totals if t <= 0) / runs, 1),
        "net_p5": pct(totals, 5), "net_median": pct(totals, 50), "net_p95": pct(totals, 95),
        "max_drawdown_median": pct(drawdowns, 50), "max_drawdown_p95": pct(drawdowns, 95),
        "max_drawdown_p95_pct": round(100 * pct(drawdowns, 95) / capital, 2) if capital else None,
    }


# ---------------------------------------------------------------------------
# Walk-forward
# ---------------------------------------------------------------------------

DEFAULT_GRID = [
    {},                                             # the saved parameters
    {"reward_risk": 1.5}, {"reward_risk": 2.5},
    {"atr_stop": 1.0}, {"atr_stop": 2.0},
]


def walk_forward(candles_by_symbol: dict, cfg: backtest.BacktestConfig, train_days: int = 60, test_days: int = 20,
                 grid: Optional[list[dict]] = None, min_train_trades: int = 20, warmup_days: int = 2) -> dict:
    """
    Rolling windows: pick the best parameter set on `train_days` (by profit factor after costs,
    among sets with enough trades), then trade it on the next `test_days` it has never seen.
    Only the test windows count. Records how many parameter sets were tried.
    """
    grid = grid or DEFAULT_GRID
    parsed = {s: sorted((backtest._parse(c) for c in cs), key=lambda c: c["time"]) for s, cs in candles_by_symbol.items() if cs}
    days = sorted({c["time"].date().isoformat() for cs in parsed.values() for c in cs})

    def window(first: int, last: int) -> dict:
        lo, hi = days[max(0, first - warmup_days)], days[last]
        return {s: [c for c in cs if lo <= c["time"].date().isoformat() <= hi] for s, cs in parsed.items()}

    base = cfg.params.to_dict()
    folds, oos_trades, oos_daily = [], [], {}
    start = 0
    while start + train_days + test_days <= len(days):
        train = (start, start + train_days - 1)
        test = (start + train_days, start + train_days + test_days - 1)
        best, best_key = None, None
        for g in grid:
            c = replace(cfg, params=StrategyParams.from_dict({**base, **g}))
            r = backtest.run(window(*train), c, entry_days=set(days[train[0]:train[1] + 1]))
            s = r["summary"]
            if s["trades"] < min_train_trades:
                continue
            key = (s["profit_factor"] or 0.0, s["net_pnl"])
            if best_key is None or key > best_key:
                best, best_key = g, key
        if best is None:
            folds.append({"train": [days[train[0]], days[train[1]]], "test": [days[test[0]], days[test[1]]],
                          "chosen": None, "note": "No parameter set had enough trades in training"})
        else:
            c = replace(cfg, params=StrategyParams.from_dict({**base, **best}))
            r = backtest.run(window(*test), c, entry_days=set(days[test[0]:test[1] + 1]))
            oos_trades += r["trades"]
            for d in r["daily"]:
                oos_daily[d["day"]] = oos_daily.get(d["day"], 0.0) + d["net_pnl"]
            folds.append({"train": [days[train[0]], days[train[1]]], "test": [days[test[0]], days[test[1]]],
                          "chosen": best, "test_summary": r["summary"]})
        start += test_days
    return {"train_days": train_days, "test_days": test_days, "parameter_sets_tried": len(grid),
            "folds": folds, "out_of_sample": backtest.summarise(oos_trades, cfg.capital),
            "out_of_sample_daily": [{"day": d, "net_pnl": round(v, 2)} for d, v in sorted(oos_daily.items())]}


# ---------------------------------------------------------------------------
# Verdict
# ---------------------------------------------------------------------------

def validate(result: dict, capital: float, wf: Optional[dict] = None, mc: Optional[dict] = None,
             thresholds: Optional[Thresholds] = None) -> dict:
    th = thresholds or Thresholds()
    m = metrics(result, capital)
    checks = []

    def check(name, ok, value, need):
        checks.append({"check": name, "passed": bool(ok), "value": value, "required": need})

    check("Enough trades", m["trades"] >= th.min_trades, m["trades"], f">= {th.min_trades}")
    pf = m["profit_factor"]
    check("Profit factor after costs", pf is not None and pf >= th.min_profit_factor, pf, f">= {th.min_profit_factor}")
    check("Not profitable only before costs", not m["profitable_before_costs_only"],
          f"gross {m['gross_pnl']}, net {m['net_pnl']}", "net > 0 when gross > 0")
    check("Maximum drawdown", m["max_drawdown_pct"] <= th.max_drawdown_pct, f"{m['max_drawdown_pct']}%", f"<= {th.max_drawdown_pct}%")
    check("Sharpe after costs", m["sharpe"] is not None and m["sharpe"] >= th.min_sharpe, m["sharpe"], f">= {th.min_sharpe}")
    if th.require_both_halves:
        sp = result.get("split", {})
        ok = "first" in sp and sp["first"]["net_pnl"] > 0 and sp["last"]["net_pnl"] > 0
        val = (sp["first"]["net_pnl"], sp["last"]["net_pnl"]) if "first" in sp else "too few days"
        check("Profitable in both the earlier and the later part", ok, val, "both > 0")
    if th.require_walk_forward:
        if wf is None:
            check("Walk-forward out of sample", False, "not run", "net > 0")
        else:
            o = wf["out_of_sample"]
            check("Walk-forward out of sample", o["trades"] > 0 and o["net_pnl"] > 0,
                  f"{o['trades']} trades, net {o['net_pnl']}", "net > 0")
    if mc is not None and mc.get("runs"):
        check("Monte Carlo chance of a net loss", mc["loss_probability_pct"] <= th.max_loss_probability_pct,
              f"{mc['loss_probability_pct']}%", f"<= {th.max_loss_probability_pct}%")
    else:
        check("Monte Carlo chance of a net loss", False, "too few trades", f"<= {th.max_loss_probability_pct}%")

    return {"passed": all(c["passed"] for c in checks), "checks": checks, "metrics": m,
            "thresholds": asdict(th),
            "note": "A pass means the rule cleared these checks on past data, not that it will make money."}


def full_report(candles_by_symbol: dict, cfg: backtest.BacktestConfig, thresholds: Optional[Thresholds] = None,
                walk: bool = True, train_days: int = 60, test_days: int = 20) -> dict:
    result = backtest.run(candles_by_symbol, cfg)
    wf = walk_forward(candles_by_symbol, cfg, train_days, test_days) if walk else None
    mc = monte_carlo(result["trades"], cfg.capital)
    v = validate(result, cfg.capital, wf, mc, thresholds)
    result.update({"metrics": v["metrics"], "walk_forward": wf, "monte_carlo": mc,
                   "validation": {k: v[k] for k in ("passed", "checks", "thresholds", "note")},
                   "params_hash": params_hash(cfg.params.to_dict(), result["symbols"])})
    return result
