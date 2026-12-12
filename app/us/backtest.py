"""
Daily backtest of the Stage A ETF portfolio, plus walk-forward, Monte Carlo and a verdict.

Cautious by design:
- Targets are computed on day t's close and traded at day t+1's close (as the live runner
  does: plan after the close, you approve during the Indian day, market-on-close next day).
- Whole shares only; sells before buys; buys never exceed cash (no leverage, no margin).
- IBKR fixed commissions, SEC and FINRA fees (estimates) and slippage on every trade.
- The unused part earns the T-bill ETF's return when its prices are available, else 0.
Results are in USD and do not include the INR/USD exchange rate or Indian tax.
"""

import hashlib
import json
import math
import random
from dataclasses import asdict, dataclass, replace
from datetime import date

import numpy as np

from app.us import costs
from app.us.strategy import TRADING_DAYS, PortfolioParams, needs_trade, target_weights
from app.us.universe import CASH, Asset


@dataclass
class PortfolioConfig:
    capital: float = 25000.0
    slippage_pct: float = 0.03
    params: PortfolioParams = None

    def __post_init__(self):
        if self.params is None:
            self.params = PortfolioParams()


def params_hash(params: dict, symbols: list[str]) -> str:
    blob = json.dumps({"params": PortfolioParams.from_dict(params).to_dict(), "symbols": sorted(symbols)}, sort_keys=True)
    return "us-" + hashlib.sha256(blob.encode()).hexdigest()[:14]


def align(bars: dict[str, list[dict]], assets: list[Asset]) -> tuple[list[str], np.ndarray, np.ndarray]:
    """Dates (ISO), prices (days x assets, NaN before an ETF exists), cash ETF closes (NaN when missing)."""
    days = sorted({str(b["date"])[:10] for s in [a.symbol for a in assets] + [CASH.symbol] for b in bars.get(s, [])})
    pos = {d: i for i, d in enumerate(days)}
    prices = np.full((len(days), len(assets)), np.nan)
    for j, a in enumerate(assets):
        for b in bars.get(a.symbol, []):
            prices[pos[str(b["date"])[:10]], j] = float(b["close"])
    cash = np.full(len(days), np.nan)
    for b in bars.get(CASH.symbol, []):
        cash[pos[str(b["date"])[:10]]] = float(b["close"])
    # Carry the last price over days an ETF did not print (holidays in one listing, gaps).
    for j in range(prices.shape[1]):
        last = np.nan
        for i in range(len(days)):
            if np.isnan(prices[i, j]):
                prices[i, j] = last if not np.isnan(last) and i > 0 and _started(prices[:i, j]) else np.nan
            else:
                last = prices[i, j]
    return days, prices, cash


def _started(col) -> bool:
    return bool(np.any(~np.isnan(col)))


def simulate(days: list[str], prices: np.ndarray, cash_px: np.ndarray, assets: list[Asset], cfg: PortfolioConfig,
             trade_from: int = 0, trade_to: int | None = None) -> dict:
    """Trades only on days trade_from..trade_to (indexes); earlier days only warm up the signals."""
    p = cfg.params
    trade_to = len(days) - 1 if trade_to is None else trade_to
    slip = cfg.slippage_pct / 100
    n = len(assets)
    shares = np.zeros(n, dtype=int)
    cash = cfg.capital
    pending = None
    navs, trades, invested = [], [], []
    total_costs = 0.0
    traded_value = 0.0
    for t in range(trade_from, trade_to + 1):
        px = prices[t]
        if t > trade_from and not np.isnan(cash_px[t]) and not np.isnan(cash_px[t - 1]):
            cash *= cash_px[t] / cash_px[t - 1]            # T-bill return on the cash part
        nav = cash + float(np.nansum(shares * np.nan_to_num(px)))
        scheduled = (t - trade_from) % max(1, p.rebalance_every) == 1 or p.rebalance_every <= 1
        if pending is not None:
            cur_w = np.where(np.isnan(px), 0, shares * np.nan_to_num(px)) / nav if nav > 0 else np.zeros(n)
            orders = []
            for i in range(n):
                if np.isnan(px[i]) or not needs_trade(cur_w[i], pending[i], p.rebalance_band):
                    continue
                if not scheduled and not (pending[i] == 0 and shares[i] > 0):
                    continue                                  # between rebalance days only exits go through
                want = int(math.floor(pending[i] * nav / px[i]))
                if want != shares[i]:
                    orders.append((i, want - shares[i]))
            for i, d in sorted(orders, key=lambda o: o[1]):          # sells (negative) first
                if d < 0:
                    q = -d
                    fill = px[i] * (1 - slip)
                    c = costs.order_cost("SELL", q, fill)
                    cash += q * fill - c
                    shares[i] -= q
                else:
                    fill = px[i] * (1 + slip)
                    c = costs.order_cost("BUY", d, fill)
                    q = d
                    if q * fill + c > cash:                          # never more than the cash we have
                        q = int((cash - costs.COMMISSION_MIN) // fill)
                        c = costs.order_cost("BUY", q, fill)
                    if q <= 0:
                        continue
                    cash -= q * fill + c
                    shares[i] += q
                    d = q
                total_costs += float(c)
                traded_value += abs(d) * px[i]
                trades.append({"date": days[t], "symbol": assets[i].symbol, "side": "BUY" if d > 0 else "SELL",
                               "shares": int(abs(d)), "price": round(float(px[i]), 2), "cost": round(float(c), 2)})
            nav = cash + float(np.nansum(shares * np.nan_to_num(px)))
        navs.append(nav)
        invested.append(1 - cash / nav if nav > 0 else 0)
        w, _ = target_weights(prices[: t + 1], assets, p)
        pending = w
    final_w, reasons = target_weights(prices[: trade_to + 1], assets, p)
    return {"days": days[trade_from: trade_to + 1], "nav": [float(x) for x in navs], "trades": trades, "costs": round(total_costs, 2),
            "traded_value": traded_value, "avg_invested": float(np.mean(invested)) if invested else 0.0,
            "final_shares": {assets[i].symbol: int(shares[i]) for i in range(n) if shares[i]},
            "final_cash": round(cash, 2), "latest_targets": reasons}


def stats(navs: list[float], capital: float | None = None) -> dict:
    nav = np.asarray(navs, dtype=float)
    if len(nav) < 2:
        return {"days": len(nav), "note": "not enough days"}
    rets = nav[1:] / nav[:-1] - 1
    years = len(rets) / TRADING_DAYS
    total = float(nav[-1] / nav[0] - 1)
    cagr = float((nav[-1] / nav[0]) ** (1 / years) - 1) if years > 0 and nav[-1] > 0 else None
    sd = float(rets.std(ddof=1))
    downside = math.sqrt(float(np.mean(np.minimum(rets, 0) ** 2)))
    peak = np.maximum.accumulate(nav)
    dd = float(np.max(1 - nav / peak))
    return {
        "days": int(len(nav)), "years": round(years, 2),
        "total_return_pct": round(100 * total, 2),
        "cagr_pct": None if cagr is None else round(100 * cagr, 2),
        "volatility_pct": round(100 * sd * math.sqrt(TRADING_DAYS), 2),
        "sharpe": round(float(rets.mean() / sd * math.sqrt(TRADING_DAYS)), 2) if sd > 0 else None,
        "sortino": round(float(rets.mean() / downside * math.sqrt(TRADING_DAYS)), 2) if downside > 0 else None,
        "max_drawdown_pct": round(100 * dd, 2),
        "calmar": round(cagr / dd, 2) if cagr is not None and dd > 0 else None,
        "final_nav": round(float(nav[-1]), 2),
    }


def yearly(days: list[str], navs: list[float]) -> list[dict]:
    out, start_nav, year = [], navs[0], days[0][:4]
    for d, v, prev in zip(days[1:], navs[1:], navs[:-1]):
        if d[:4] != year:
            out.append({"year": year, "return_pct": round(100 * (prev / start_nav - 1), 2)})
            start_nav, year = prev, d[:4]
    out.append({"year": year, "return_pct": round(100 * (navs[-1] / start_nav - 1), 2)})
    return out


def first_tradable(prices: np.ndarray, p: PortfolioParams) -> int:
    """First day on which at least one ETF has enough history for a signal."""
    need = max(p.sma_days, p.momentum_days, p.vol_days) + 1
    counts = np.cumsum(~np.isnan(prices), axis=0)
    ok = np.where((counts >= need).any(axis=1))[0]
    return int(ok[0]) if len(ok) else len(prices) - 1


def run(bars: dict, assets: list[Asset], cfg: PortfolioConfig) -> dict:
    days, prices, cash_px = align(bars, assets)
    start = first_tradable(prices, cfg.params)
    sim = simulate(days, prices, cash_px, assets, cfg, trade_from=start)
    s = stats(sim["nav"])
    avg_nav = float(np.mean(sim["nav"]))
    years = max(s.get("years", 0) or 0, 1e-9)
    s.update({"trades": len(sim["trades"]), "costs": float(sim["costs"]),
              "costs_pct_per_year": round(float(100 * sim["costs"] / avg_nav / years), 3),
              "turnover_per_year": round(float(sim["traded_value"] / avg_nav / years), 2),
              "avg_invested_pct": round(100 * sim["avg_invested"], 1)})
    bench = None
    spy = next((j for j, a in enumerate(assets) if a.symbol == "SPY"), None)
    if spy is not None:
        col = prices[start:, spy]
        if not np.isnan(col).any():
            bench = stats(list(cfg.capital * col / col[0]))
            bench["name"] = "Buy and hold SPY (no costs)"
    half = len(sim["nav"]) // 2
    return {"symbols": [a.symbol for a in assets], "first_day": sim["days"][0], "last_day": sim["days"][-1],
            "config": {"capital": cfg.capital, "slippage_pct": cfg.slippage_pct, "params": cfg.params.to_dict()},
            "summary": s, "benchmark": bench, "yearly": yearly(sim["days"], sim["nav"]),
            "halves": {"first": stats(sim["nav"][: half + 1]), "last": stats(sim["nav"][half:])},
            "equity": [{"day": d, "nav": round(v, 2)} for d, v in zip(sim["days"], sim["nav"])][::5],
            "trades": sim["trades"][-500:], "latest_targets": sim["latest_targets"],
            "params_hash": params_hash(cfg.params.to_dict(), [a.symbol for a in assets])}


# ---------------------------------------------------------------------------
# Walk-forward and Monte Carlo
# ---------------------------------------------------------------------------

GRID = [{"sma_days": s, "target_vol": v} for s in (150, 200, 250) for v in (0.08, 0.10, 0.12)]


def walk_forward(bars: dict, assets: list[Asset], cfg: PortfolioConfig, train_years: int = 3, test_years: int = 1,
                 grid: list[dict] | None = None) -> dict:
    grid = grid or GRID
    days, prices, cash_px = align(bars, assets)
    start = first_tradable(prices, PortfolioParams(sma_days=max(g.get("sma_days", 200) for g in grid)))
    tr, te = train_years * TRADING_DAYS, test_years * TRADING_DAYS
    folds, oos = [], []
    i = start
    while i + tr + te <= len(days):
        best, best_sharpe = None, None
        for g in grid:
            c = replace(cfg, params=PortfolioParams.from_dict({**cfg.params.to_dict(), **g}))
            sh = stats(simulate(days, prices, cash_px, assets, c, i, i + tr - 1)["nav"]).get("sharpe")
            if sh is not None and (best_sharpe is None or sh > best_sharpe):
                best, best_sharpe = g, sh
        c = replace(cfg, params=PortfolioParams.from_dict({**cfg.params.to_dict(), **(best or {})}))
        sim = simulate(days, prices, cash_px, assets, c, i + tr, i + tr + te - 1)
        r = np.asarray(sim["nav"])
        oos += list(r[1:] / r[:-1] - 1)
        folds.append({"train": [days[i], days[i + tr - 1]], "test_period": [days[i + tr], days[i + tr + te - 1]],
                      "chosen": best, "train_sharpe": best_sharpe, "test_stats": stats(sim["nav"])})
        i += te
    oos_nav = [1.0] + list(np.cumprod(1 + np.asarray(oos))) if oos else []
    return {"train_years": train_years, "test_years": test_years, "parameter_sets_tried": len(grid),
            "folds": folds, "out_of_sample": stats(oos_nav) if len(oos_nav) > 1 else {"note": "too little history"}}


def monte_carlo(navs: list[float], runs: int = 1000, horizon_days: int = 5 * TRADING_DAYS, block: int = 21, seed: int = 7) -> dict:
    """Stitch random 21-day blocks of the real daily returns into 5-year paths."""
    nav = np.asarray(navs)
    rets = nav[1:] / nav[:-1] - 1
    if len(rets) < block * 5:
        return {"runs": 0, "note": "too little history"}
    rng = random.Random(seed)
    cagrs, dds = [], []
    for _ in range(runs):
        path = []
        while len(path) < horizon_days:
            k = rng.randrange(0, len(rets) - block)
            path.extend(rets[k:k + block])
        eq = np.cumprod(1 + np.asarray(path[:horizon_days]))
        cagrs.append(eq[-1] ** (TRADING_DAYS / horizon_days) - 1)
        dds.append(float(np.max(1 - eq / np.maximum.accumulate(eq))))
    cagrs.sort()
    dds.sort()
    pick = lambda xs, q: round(100 * xs[min(len(xs) - 1, int(q * len(xs)))], 2)  # noqa: E731
    return {"runs": runs, "horizon_years": horizon_days / TRADING_DAYS,
            "loss_probability_pct": round(100 * sum(1 for c in cagrs if c < 0) / runs, 1),
            "cagr_p5_pct": pick(cagrs, .05), "cagr_median_pct": pick(cagrs, .5), "cagr_p95_pct": pick(cagrs, .95),
            "max_drawdown_p95_pct": pick(dds, .95)}


@dataclass
class PortfolioThresholds:
    min_years: float = 5.0
    min_sharpe: float = 0.5
    max_drawdown_pct: float = 25.0
    max_costs_pct_per_year: float = 0.5
    min_oos_sharpe: float = 0.3
    max_loss_probability_pct: float = 20.0

    @classmethod
    def from_dict(cls, d):
        return cls(**{k: v for k, v in (d or {}).items() if k in cls.__dataclass_fields__})


def validate(result: dict, wf: dict | None, mc: dict | None, th: PortfolioThresholds | None = None) -> dict:
    th = th or PortfolioThresholds()
    s, checks = result["summary"], []

    def check(name, ok, value, need):
        checks.append({"check": name, "passed": bool(ok), "value": value, "required": need})
    check("Years of history", (s.get("years") or 0) >= th.min_years, s.get("years"), f">= {th.min_years}")
    check("Sharpe after costs", s.get("sharpe") is not None and s["sharpe"] >= th.min_sharpe, s.get("sharpe"), f">= {th.min_sharpe}")
    check("Maximum drawdown", s.get("max_drawdown_pct", 100) <= th.max_drawdown_pct, f"{s.get('max_drawdown_pct')}%", f"<= {th.max_drawdown_pct}%")
    check("Costs per year", s.get("costs_pct_per_year", 99) <= th.max_costs_pct_per_year, f"{s.get('costs_pct_per_year')}%", f"<= {th.max_costs_pct_per_year}%")
    h = result["halves"]
    check("Growing in both the earlier and the later half",
          (h["first"].get("cagr_pct") or -1) > 0 and (h["last"].get("cagr_pct") or -1) > 0,
          (h["first"].get("cagr_pct"), h["last"].get("cagr_pct")), "both > 0")
    o = (wf or {}).get("out_of_sample", {})
    check("Walk-forward out of sample", (o.get("cagr_pct") or -1) > 0 and (o.get("sharpe") or -1) >= th.min_oos_sharpe,
          f"CAGR {o.get('cagr_pct')}%, Sharpe {o.get('sharpe')}" if o.get("days") else "not run", f"CAGR > 0, Sharpe >= {th.min_oos_sharpe}")
    if mc and mc.get("runs"):
        check("Monte Carlo chance of losing over 5 years", mc["loss_probability_pct"] <= th.max_loss_probability_pct,
              f"{mc['loss_probability_pct']}%", f"<= {th.max_loss_probability_pct}%")
    else:
        check("Monte Carlo chance of losing over 5 years", False, "too little history", f"<= {th.max_loss_probability_pct}%")
    return {"passed": all(c["passed"] for c in checks), "checks": checks, "thresholds": asdict(th),
            "note": "A pass means the rule cleared these checks on past prices, not that it will make money. "
                    "USD results; INR moves and Indian tax are not included."}


def full_report(bars: dict, assets: list[Asset], cfg: PortfolioConfig, thresholds: dict | None = None, walk: bool = True) -> dict:
    result = run(bars, assets, cfg)
    wf = walk_forward(bars, assets, cfg) if walk else None
    days, prices, cash_px = align(bars, assets)
    sim = simulate(days, prices, cash_px, assets, cfg, first_tradable(prices, cfg.params))
    mc = monte_carlo(sim["nav"])
    result.update({"walk_forward": wf, "monte_carlo": mc,
                   "validation": validate(result, wf, mc, PortfolioThresholds.from_dict(thresholds))})
    return result
