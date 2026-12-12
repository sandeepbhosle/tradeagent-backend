"""
Estimated charges for one NSE intraday (MIS) equity round trip on Zerodha.

These rates are an ESTIMATE from Zerodha's published intraday equity charges as known
when this was written; they change. Check them against Zerodha's brokerage calculator
and update the constants below if they differ.
"""

BROKERAGE_RATE = 0.0003          # 0.03% per executed order ...
BROKERAGE_CAP = 20.0             # ... or Rs 20, whichever is lower
STT_SELL_RATE = 0.00025          # 0.025% on the sell side
EXCHANGE_RATE = 0.0000297        # NSE transaction charge, both sides
SEBI_RATE = 0.000001             # Rs 10 per crore, both sides
STAMP_BUY_RATE = 0.00003         # 0.003% on the buy side
GST_RATE = 0.18                  # on brokerage + exchange + SEBI charges


def round_trip(qty: int, buy_price: float, sell_price: float) -> float:
    """Total charges in rupees for buying and selling qty shares (either order)."""
    buy, sell = qty * buy_price, qty * sell_price
    brokerage = min(BROKERAGE_CAP, buy * BROKERAGE_RATE) + min(BROKERAGE_CAP, sell * BROKERAGE_RATE)
    exchange = (buy + sell) * EXCHANGE_RATE
    sebi = (buy + sell) * SEBI_RATE
    gst = GST_RATE * (brokerage + exchange + sebi)
    stt = sell * STT_SELL_RATE
    stamp = buy * STAMP_BUY_RATE
    return round(brokerage + exchange + sebi + gst + stt + stamp, 2)


def for_trade(side: str, qty: int, entry: float, exit_price: float) -> float:
    """side is the entry side: a BUY trade buys at entry, a SELL trade (short) sells at entry."""
    if side == "BUY":
        return round_trip(qty, entry, exit_price)
    return round_trip(qty, exit_price, entry)
