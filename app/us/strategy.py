"""
Stage A strategy: long-only trend following with volatility targeting on ETFs.

For each ETF, on the day's close:
  1. Trend: hold it only if the close is above its `sma_days` average AND its return over
     `momentum_days` is positive. Otherwise it is out.
  2. Size: ETFs that are in get weights inversely proportional to their recent volatility
     (calmer assets get more), then the whole portfolio is scaled so its estimated
     volatility is `target_vol` a year. Never above 100% invested (no leverage).
  3. Caps: at most `max_weight` per ETF and the group caps (e.g. crypto 15%).
  4. Whatever is left goes to the cash ETF (T-bills).
The same function runs in the backtest and live, on closing prices only.
"""

from dataclasses import asdict, dataclass, field, fields

import numpy as np

from app.us.universe import DEFAULT_GROUP_CAPS, Asset

TRADING_DAYS = 252


@dataclass
class PortfolioParams:
    sma_days: int = 200
    momentum_days: int = 252
    vol_days: int = 63
    target_vol: float = 0.10          # 10% a year
    max_weight: float = 0.25
    rebalance_band: float = 0.03      # trade an ETF only when its weight is off by more than 3% of the portfolio
    rebalance_every: int = 5          # look at rebalancing once a week; exits (trend broken) go through any day
    group_caps: dict = field(default_factory=lambda: dict(DEFAULT_GROUP_CAPS))

    @classmethod
    def from_dict(cls, d: dict | None) -> "PortfolioParams":
        names = {f.name for f in fields(cls)}
        base = cls()
        out = {}
        for k, v in (d or {}).items():
            if k not in names:
                continue
            out[k] = {**DEFAULT_GROUP_CAPS, **{g: float(c) for g, c in dict(v).items()}} if k == "group_caps" \
                else type(getattr(base, k))(v)
        return cls(**out)

    def to_dict(self) -> dict:
        return asdict(self)


LIMITS = {                                    # allowed ranges for settings typed in the dashboard
    "sma_days": (20, 400), "momentum_days": (20, 504), "vol_days": (20, 252), "target_vol": (0.02, 0.30),
    "max_weight": (0.05, 1.0), "rebalance_band": (0.005, 0.20), "rebalance_every": (1, 63),
}


def param_errors(d: dict | None) -> list[str]:
    """Plain-language problems with user-supplied parameters (empty list when fine)."""
    errors = []
    for k, v in (d or {}).items():
        if k == "group_caps":
            if not isinstance(v, dict):
                errors.append("group caps must be a mapping")
                continue
            for g, cap in v.items():
                try:
                    if not 0 <= float(cap) <= 1:
                        errors.append(f"{g} cap must be between 0% and 100%")
                except (TypeError, ValueError):
                    errors.append(f"{g} cap is not a number")
            continue
        if k not in LIMITS:
            continue
        lo, hi = LIMITS[k]
        try:
            x = float(v)
        except (TypeError, ValueError):
            errors.append(f"{k} is not a number")
            continue
        if not lo <= x <= hi:
            errors.append(f"{k} must be between {lo} and {hi}")
    return errors


def target_weights(prices: np.ndarray, assets: list[Asset], p: PortfolioParams) -> tuple[np.ndarray, list[dict]]:
    """
    prices: closes, shape (days, assets), NaN where an ETF had not started trading yet.
    Uses only rows up to and including the last one. Returns (weights, reasons).
    """
    n = len(assets)
    w = np.zeros(n)
    reasons = [{"symbol": a.symbol, "group": a.group, "in": False} for a in assets]
    need = max(p.sma_days, p.momentum_days, p.vol_days) + 1
    eligible = []
    for i in range(n):
        col = prices[:, i]
        hist = col[~np.isnan(col)]
        r = reasons[i]
        if len(hist) < need or np.isnan(col[-1]):
            r["why"] = f"only {len(hist)} days of prices (needs {need})"
            continue
        last = hist[-1]
        sma = hist[-p.sma_days:].mean()
        mom = last / hist[-p.momentum_days - 1] - 1
        r.update({"close": round(float(last), 2), "sma": round(float(sma), 2), "momentum_pct": round(100 * float(mom), 1)})
        if last > sma and mom > 0:
            eligible.append(i)
            r["in"] = True
            r["why"] = f"trend up: close above its {p.sma_days}-day average and up {100 * mom:.1f}% over {p.momentum_days} days"
        else:
            r["why"] = ("close below its average" if last <= sma else "") + \
                       (" and " if last <= sma and mom <= 0 else "") + \
                       (f"down {abs(100 * mom):.1f}% over {p.momentum_days} days" if mom <= 0 else "")
            r["why"] = "trend down: " + r["why"].strip()
    if not eligible:
        return w, reasons

    rets = np.diff(np.log(prices[-p.vol_days - 1:, eligible]), axis=0)
    vols = rets.std(axis=0, ddof=1) * np.sqrt(TRADING_DAYS)
    vols = np.where(vols > 1e-6, vols, 1e-6)
    raw = (1 / vols) / (1 / vols).sum()
    cov = np.cov(rets, rowvar=False, ddof=1) * TRADING_DAYS if len(eligible) > 1 else np.array([[vols[0] ** 2]])
    port_vol = float(np.sqrt(raw @ np.atleast_2d(cov) @ raw))
    scale = min(1.0, p.target_vol / port_vol) if port_vol > 0 else 0.0
    w[eligible] = raw * scale

    w = np.minimum(w, p.max_weight)
    for group, cap in (p.group_caps or {}).items():
        idx = [i for i, a in enumerate(assets) if a.group == group]
        total = w[idx].sum()
        if total > cap > 0:
            w[idx] *= cap / total
    for k, i in enumerate(eligible):
        reasons[i]["vol_pct"] = round(100 * float(vols[k]), 1)
    for i in range(n):
        reasons[i]["weight_pct"] = round(100 * float(w[i]), 2)
    return w, reasons


def needs_trade(current: float, target: float, band: float) -> bool:
    """Trade when the gap is bigger than the band, or to fully enter or exit a position."""
    if target == 0 and current > 0:
        return True
    if current == 0 and target > 0:
        return target >= band / 2
    return abs(target - current) > band
