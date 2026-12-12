from datetime import datetime, time, timezone

from app.trading.rules import (Candle, RiskGuard, ema, entry_window, market_open, position_size, rsi, trade_pnl, vwap)

UTC = timezone.utc


def utc(h, m, day=14):     # 14 Dec 2026 is a Monday
    return datetime(2026, 12, day, h, m, tzinfo=UTC)


def test_market_time_is_india_time_not_server_time():
    # 04:30 UTC is 10:00 IST: open. The old code compared server (UTC) hours and blocked nothing at 9:20 IST.
    assert entry_window(utc(4, 30))[0]
    assert not entry_window(utc(3, 50))[0]           # 09:20 IST, first 15 minutes
    assert not entry_window(utc(9, 35))[0]           # 15:05 IST, after the last entry time
    assert not market_open(utc(3, 40))               # 09:10 IST, before the open
    assert market_open(utc(3, 45))                   # 09:15 IST
    assert not market_open(utc(10, 0))               # 15:30 IST, closed


def test_naive_datetimes_are_treated_as_utc():
    assert entry_window(datetime(2026, 12, 14, 4, 30))[0]


def test_weekend_is_closed():
    assert not entry_window(utc(4, 30, day=12))[0]   # Saturday


def test_custom_last_entry_time():
    assert not entry_window(utc(8, 35), last_entry=time(14, 0))[0]   # 14:05 IST


def test_position_size_by_risk_and_cash():
    # 1% of 25,000 = 250 at risk; 2 per share -> 125 shares; cash cap 25,000/100 = 250.
    assert position_size(100, 98, 25000, 1.0, 25000) == 125
    # Cash cap wins: 5,000 / 100 = 50 shares.
    assert position_size(100, 98, 25000, 1.0, 5000) == 50
    # Stop too far for the risk: 250 / 300 -> 0 shares, so no trade.
    assert position_size(1000, 700, 25000, 1.0, 25000) == 0
    assert position_size(100, 100, 25000, 1.0, 25000) == 0


def test_loss_limit_counts_closed_and_open_losses_and_resets_each_day():
    g = RiskGuard(max_capital=25000, max_daily_loss=1000, max_positions=2)
    now = utc(5, 0)
    assert g.can_open(now)[0]
    g.closed(-600)
    g.unrealised_pnl = -450
    ok, why = g.can_open(now)
    assert not ok and "Daily loss limit" in why
    # The old RiskGuard never recorded P&L, so this limit could not trigger.
    assert g.can_open(utc(5, 0, day=15))[0]           # next day starts clean


def test_open_positions_go_down_when_closed():
    g = RiskGuard(max_capital=25000, max_daily_loss=1000, max_positions=1)
    g.roll_day(utc(5, 0))
    g.opened()
    assert not g.can_open(utc(5, 0))[0]
    g.closed(100)
    assert g.can_open(utc(5, 0))[0]


def test_stop_and_target_must_be_on_the_right_side():
    g = RiskGuard(max_capital=1, max_daily_loss=1, max_positions=1)
    assert g.check_levels("BUY", 100, 104, 98)[0]
    assert not g.check_levels("BUY", 100, 104, 101)[0]      # stop above entry on a BUY
    assert g.check_levels("SELL", 100, 96, 102)[0]
    assert not g.check_levels("SELL", 100, 104, 102)[0]     # target above entry on a SELL
    assert not g.check_levels("BUY", 100, 101, 98)[0]       # risk/reward 0.5


def test_trade_pnl():
    assert trade_pnl("BUY", 10, 100, 105) == 50
    assert trade_pnl("SELL", 10, 100, 105) == -50


def test_candle_volume_uses_the_increase_of_the_running_total():
    c = Candle(300)
    t0 = 1_700_000_100 - (1_700_000_100 % 300)
    c.tick(100, 1000, t0 + 1)
    c.tick(101, 1500, t0 + 60)
    c.tick(99, 1700, t0 + 120)
    c.tick(100, 1800, t0 + 301)      # next candle
    closed = c.last_n()
    assert len(closed) == 1
    # 1500-1000 + 1700-1500 = 700. The old code summed the running totals: 1000+1500+1700.
    assert closed[0]["volume"] == 700
    assert (closed[0]["open"], closed[0]["high"], closed[0]["low"], closed[0]["close"]) == (100, 101, 99, 99)


def test_indicators():
    assert ema([1, 2, 3], 9) == 3
    assert ema([10] * 30, 9) == 10
    assert rsi([1] * 20) == 50.0
    assert rsi(list(range(20))) == 100.0
    assert vwap([{"high": 11, "low": 9, "close": 10, "volume": 10}, {"high": 21, "low": 19, "close": 20, "volume": 30}]) == 17.5
