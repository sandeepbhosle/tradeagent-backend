"""
The Stage A universe: liquid US-listed ETFs only (no single stocks, options, futures or
leverage), so it fits what a resident Indian can hold abroad under LRS.
Groups carry caps; the cash ETF holds whatever the strategy does not use.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Asset:
    symbol: str
    name: str
    group: str        # equity / bonds / real / crypto / cash


DEFAULT_UNIVERSE = [
    Asset("SPY", "US large caps (S&P 500)", "equity"),
    Asset("QQQ", "US Nasdaq-100", "equity"),
    Asset("IWM", "US small caps (Russell 2000)", "equity"),
    Asset("EFA", "Developed markets ex-US", "equity"),
    Asset("EEM", "Emerging markets", "equity"),
    Asset("TLT", "US Treasuries 20+ years", "bonds"),
    Asset("IEF", "US Treasuries 7-10 years", "bonds"),
    Asset("GLD", "Gold", "real"),
    Asset("DBC", "Commodities", "real"),
    Asset("VNQ", "US real estate (REITs)", "real"),
    Asset("IBIT", "Spot bitcoin", "crypto"),
    Asset("ETHA", "Spot ether", "crypto"),
]
CASH = Asset("SGOV", "US Treasury bills 0-3 months (cash)", "cash")

DEFAULT_GROUP_CAPS = {"crypto": 0.15, "equity": 0.70, "bonds": 0.60, "real": 0.40}


def universe_from(symbols: list[str] | None) -> list[Asset]:
    """Custom symbols keep the default group where known; unknown ones count as equity."""
    if not symbols:
        return list(DEFAULT_UNIVERSE)
    known = {a.symbol: a for a in DEFAULT_UNIVERSE}
    out = []
    for s in symbols:
        s = s.strip().upper()
        if s and s != CASH.symbol:
            out.append(known.get(s, Asset(s, s, "equity")))
    return out
