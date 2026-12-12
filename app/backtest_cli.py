"""
Backtest from the command line.

  # With Kite (reads KITE_API_KEY and KITE_ACCESS_TOKEN from the environment):
  python -m app.backtest_cli --symbols RELIANCE,TCS,INFY --from 2026-06-01 --to 2026-11-30

  # With your own CSV files (data/my-candles/RELIANCE.csv ...):
  python -m app.backtest_cli --symbols RELIANCE --from 2026-06-01 --to 2026-11-30 --csv-dir data/my-candles

Writes <out>/backtest-<time>.json (everything) and <out>/backtest-<time>-trades.csv.
"""

import argparse
import asyncio
import csv
import json
import os
import sys
from datetime import date, datetime
from pathlib import Path

from app.trading import backtest, history, validation
from app.trading.strategy import StrategyParams


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Backtest the fixed-rule strategy on 5-minute candles")
    p.add_argument("--symbols", required=True, help="Comma-separated NSE symbols, e.g. RELIANCE,TCS")
    p.add_argument("--from", dest="start", required=True, type=date.fromisoformat)
    p.add_argument("--to", dest="end", required=True, type=date.fromisoformat)
    p.add_argument("--csv-dir", type=Path, help="Use <dir>/<SYMBOL>.csv instead of Kite")
    p.add_argument("--cache-dir", type=Path, default=Path("data/candles"))
    p.add_argument("--out", type=Path, default=Path("backtests"))
    for name, default in [("capital", 25000.0), ("risk-per-trade-pct", 1.0), ("max-capital", 25000.0),
                          ("max-daily-loss", 2500.0), ("slippage-pct", 0.02)]:
        p.add_argument(f"--{name}", type=float, default=default)
    p.add_argument("--max-positions", type=int, default=2)
    p.add_argument("--no-walk-forward", action="store_true", help="Skip the slower walk-forward test")
    for f, v in StrategyParams().to_dict().items():
        p.add_argument(f"--{f.replace('_', '-')}", type=type(v), default=v)
    return p.parse_args(argv)


def print_summary(result: dict) -> None:
    s = result["summary"]
    print(f"\nBacktest {', '.join(result['symbols'])}  {result['first_day']} to {result['last_day']}")
    print(f"  Trades {s['trades']}  wins {s['wins']}  losses {s['losses']}  win rate {s['win_rate_pct']}%")
    print(f"  Net P&L Rs {s['net_pnl']:,.2f} ({s['return_pct']}% of capital) after charges Rs {s['charges']:,.2f}")
    print(f"  Average win Rs {s['avg_win']:,.2f}  average loss Rs {s['avg_loss']:,.2f}  per trade Rs {s['expectancy']:,.2f}")
    print(f"  Profit factor {s['profit_factor']}  max drawdown Rs {s['max_drawdown']:,.2f} ({s['max_drawdown_pct']}%)")
    print(f"  Exits {s['exits']}")
    sp = result["split"]
    if "first" in sp:
        for label in ("first", "last"):
            x = sp[label]
            print(f"  {label:5} part (cut {sp['cut_day']}): {x['trades']} trades, win rate {x['win_rate_pct']}%, "
                  f"net Rs {x['net_pnl']:,.2f}, profit factor {x['profit_factor']}")
    print("  Charges are an estimate; past results do not predict future results.\n")


def print_validation(result: dict) -> None:
    m = result["metrics"]
    print(f"  Sharpe {m['sharpe']}  Sortino {m['sortino']}  CAGR {m['cagr_pct']}%  turnover {m['turnover_x_capital']}x capital  "
          f"cost per trade Rs {m['cost_per_trade']}  return on deployed {m['return_on_deployed_pct']}%")
    mc = result["monte_carlo"]
    if mc.get("runs"):
        print(f"  Monte Carlo: chance of a net loss {mc['loss_probability_pct']}%, "
              f"5th-95th percentile net Rs {mc['net_p5']:,.0f} to Rs {mc['net_p95']:,.0f}")
    wf = result.get("walk_forward")
    if wf:
        o = wf["out_of_sample"]
        print(f"  Walk-forward ({len(wf['folds'])} windows, {wf['parameter_sets_tried']} parameter sets): "
              f"out-of-sample {o['trades']} trades, net Rs {o['net_pnl']:,.2f}, profit factor {o['profit_factor']}")
    v = result["validation"]
    print(f"\n  VALIDATION: {'PASSED' if v['passed'] else 'FAILED'}  (id {result['params_hash']})")
    for c in v["checks"]:
        print(f"    [{'x' if c['passed'] else ' '}] {c['check']}: {c['value']} (needs {c['required']})")
    print(f"  {v['note']}\n")


def main(argv=None) -> int:
    a = parse_args(argv)
    symbols = [s.strip().upper() for s in a.symbols.split(",") if s.strip()]
    if a.csv_dir:
        candles = history.from_csv_dir(a.csv_dir, symbols, a.start, a.end)
    else:
        api_key, token = os.getenv("KITE_API_KEY", ""), os.getenv("KITE_ACCESS_TOKEN", "")
        if not (api_key and token):
            print("Set KITE_API_KEY and KITE_ACCESS_TOKEN, or use --csv-dir.", file=sys.stderr)
            return 2
        from kiteconnect import KiteConnect
        kite = KiteConnect(api_key=api_key)
        kite.set_access_token(token)
        candles = asyncio.run(history.from_kite(kite, symbols, a.start, a.end, a.cache_dir))

    params = StrategyParams.from_dict({f: getattr(a, f) for f in StrategyParams().to_dict()})
    cfg = backtest.BacktestConfig(capital=a.capital, risk_per_trade_pct=a.risk_per_trade_pct, max_capital=a.max_capital,
                                  max_daily_loss=a.max_daily_loss, max_positions=a.max_positions,
                                  slippage_pct=a.slippage_pct, params=params)
    result = validation.full_report(candles, cfg, walk=not a.no_walk_forward)
    print_summary(result)
    print_validation(result)

    a.out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    (a.out / f"backtest-{stamp}.json").write_text(json.dumps(result, indent=1))
    with open(a.out / f"backtest-{stamp}-trades.csv", "w", newline="") as f:
        if result["trades"]:
            w = csv.DictWriter(f, fieldnames=list(result["trades"][0]))
            w.writeheader()
            w.writerows(result["trades"])
    print(f"Saved {a.out / f'backtest-{stamp}.json'} and the trades CSV.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
