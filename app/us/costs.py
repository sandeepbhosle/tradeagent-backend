"""
Estimated US trading costs for an IBKR Pro "Fixed" pricing account. ESTIMATES: these rates
change; check IBKR's commissions page and the current SEC Section 31 rate and FINRA TAF.
"""

COMMISSION_PER_SHARE = 0.005     # USD
COMMISSION_MIN = 1.00            # per order
COMMISSION_MAX_PCT = 0.01        # 1% of trade value
SEC_FEE_RATE = 0.0000278         # on sale proceeds (Section 31), varies by fiscal year
FINRA_TAF_PER_SHARE = 0.000166   # on shares sold
FINRA_TAF_MAX = 8.30


def order_cost(side: str, shares: int, price: float) -> float:
    if shares <= 0:
        return 0.0
    value = shares * price
    commission = min(max(COMMISSION_MIN, COMMISSION_PER_SHARE * shares), COMMISSION_MAX_PCT * value)
    fees = 0.0
    if side == "SELL":
        fees = value * SEC_FEE_RATE + min(FINRA_TAF_MAX, FINRA_TAF_PER_SHARE * shares)
    return round(commission + fees, 4)
