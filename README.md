# TradeAgent backend (NEXUS AI, v1)

The plan for the full platform is in `docs/NEXUS-MASTER-PROMPT.md` and the current design in
`docs/ARCHITECTURE.md`. This repository is its first stage: NSE cash equity through Zerodha.

**Dashboard:** open the server's address (e.g. http://127.0.0.1:8000). It works like an
Obsidian vault: every trade, signal, stock, day, strategy and backtest is a note, and every
number links back to where it came from (trade → signal → stock / day → strategy → the
backtests that validated it → audit log), with backlinks, a graph view, a command palette
(Ctrl/Cmd+P), live approvals and the kill switch always in reach. *Export as Obsidian vault*
downloads the same notes as markdown with `[[links]]` to open in the Obsidian app.

**Install on the Mac Studio or the GPU machine:** see `docs/INSTALL.md`.

A personal intraday assistant for one Zerodha account. During market hours it watches the
stocks on your watchlist and, a few seconds after every 5-minute candle closes, checks a fixed
rule (below). The backtest runs exactly the same rule on past candles, so you can see how it
would have done before trusting it. Each signal is checked against your limits, sized by rule,
and waits for your approval. Paper trading is the default. Live trading always needs your
approval on every trade unless the strategy has passed validation and you switch on an
automatic mode for it. Asking Claude instead of the rule is still possible
(`signal_source: "ai"`), but it cannot be backtested and never trades automatically in live mode.

This is not investment advice and nothing here has been shown to make money. Paper-trade it
for weeks before you consider live mode.

## The rules the agent enforces

| Rule | Default | Setting |
|---|---|---|
| Only Monday to Friday, 9:15-15:30 IST; no new trades before 9:30 or after 15:00 | | `last_entry_time` |
| Square-off of everything the agent opened | 15:10 IST | `squareoff_time` |
| Daily loss limit (closed + open losses; in live mode from Kite's own P&L) | ₹2,500 | `max_daily_loss` |
| Open positions, counting trades waiting for approval | 2 | `max_positions` |
| Loss at the stop-loss, as % of capital: sets the quantity | 1% of ₹25,000 | `risk_per_trade_pct`, `capital` |
| Most money in one position | ₹25,000 | `max_capital` |
| Stop-loss and target on the right side; reward at least 1.5x the risk | 1.5 | `min_rr` |
| Minimum confidence from the AI | 70 | `min_confidence` |
| An approval expires, or is refused if the price moved | 180 s / 0.3% | `approval_ttl_seconds`, `max_price_drift_pct` |
| Indices (NIFTY 50 ...) can be watched but never traded | | |

## Operating modes (`approval_mode`)

| Mode | Paper | Live |
|---|---|---|
| `always` (default) | every order waits for your approval | every order waits for your approval |
| `semi` | orders up to `semi_auto_max_order_value` go by themselves | same, only with `live_auto_confirmed: true` and a passing validation |
| `auto` | every order goes by itself | only with `live_auto_confirmed: true` and a passing validation |

"Passing validation" means a saved backtest whose verdict is PASSED for exactly the current
strategy settings and watchlist (any change needs a new validation). The agent refuses to start
otherwise.

## Kill switch and automatic halts

- `POST /api/risk/kill/{user_id}` `{"reason": "...", "flatten": false}` (or the WebSocket
  action `kill`): stops new orders at once, drops waiting approvals, cancels unfilled entries;
  with `flatten: true` it also closes the agent's open positions. It stays on across restarts.
- `POST /api/risk/resume/{user_id}` clears it; `GET /api/risk/{user_id}` shows the state.
- New orders also stop by themselves after `max_broker_errors` (3) broker errors in a row, or a
  drawdown of `max_portfolio_drawdown_pct` (10% of capital) from the peak of your saved results.
- No new entry in a stock whose live price is older than `stale_feed_seconds` (60).
- One position (or waiting approval) per stock; a signal is never sent to the broker twice.
- Exits, stop-losses and the square-off keep working while new orders are halted.

## Audit log

Every login, settings change (which fields, never the key values), signal, approval, order,
fill, close, backtest, kill and resume is written to an append-only log where each entry carries
the hash of the one before. `GET /api/audit/{user_id}?verify=true` lists it and checks the chain;
an edited or deleted row shows where the chain breaks.

## Order flow

Live order flow: LIMIT entry -> wait for the fill (cancelled after 180 s) -> only then the
SL-M stop-loss -> exit at the target -> square-off. If the stop-loss order fails, the
position is closed at once. Positions you open yourself in Kite are never touched.

In AI mode the AI never chooses the quantity. Its answer comes back in a fixed format; a
refusal, a cut-off or an unreadable answer counts as HOLD. There is no AI call when no trade
could be taken (market closed, loss limit, positions full), so nothing is spent then.

## The rule (`signal_source: "rules"`, the default)

On closed 5-minute candles:

- **BUY** when EMA9 crosses above EMA21, the close is above the day's VWAP, and RSI(14) is 50-70.
- **SELL** (short) when EMA9 crosses below EMA21, the close is below VWAP, and RSI is 30-50.
- **Stop-loss** 1.5 x ATR(14) from the entry (at least 0.3% of the price); **target** 2 x that distance.

Every number can be changed in the `strategy` setting (`fast`, `slow`, `rsi_long_min`,
`atr_stop`, `reward_risk` ...). The candle that is still forming is never used.

## Backtest

The backtest replays the rule candle by candle with your limits (loss limit, open positions,
entry window, square-off), and is deliberately cautious:

- a signal is entered at the **next** candle's open, plus 0.02% slippage (and 0.02% on the exit);
- if one candle touches both the stop and the target, the **stop** counts;
- a gap through the stop fills at the open;
- estimated Zerodha intraday charges come off every trade (`app/trading/charges.py`; check the
  rates against Zerodha's brokerage calculator, they change).

From the command line (candles are downloaded once and kept in `data/candles/`):

```bash
KITE_API_KEY=... KITE_ACCESS_TOKEN=... \
python -m app.backtest_cli --symbols RELIANCE,TCS,INFY --from 2026-06-01 --to 2026-11-30
# or with your own files <dir>/<SYMBOL>.csv (time,open,high,low,close,volume):
python -m app.backtest_cli --symbols RELIANCE --from 2026-06-01 --to 2026-11-30 --csv-dir my-candles
```

Or `POST /api/backtest/{user_id}` with `{"start": "2026-06-01", "end": "2026-11-30"}` (your saved
watchlist, keys and limits; at most 5 stocks and 200 days). Results are saved:
`GET /api/backtest/{user_id}` lists them, `GET /api/backtest/{user_id}/{id}` has every trade.

The report shows trades, win rate, net P&L after charges, average win and loss, expectancy,
profit factor, maximum drawdown, Sharpe, Sortino, CAGR, turnover, cost per trade, return on
deployed capital, exits by reason, results per stock, and the first 70% vs the last 30%.

It also runs:
- a **walk-forward test**: on rolling windows it picks the best of a few parameter sets on 60
  days and trades it on the next 20 days it has never seen; only those unseen days count;
- a **Monte Carlo test**: 1,000 reshuffles of the trades, giving the chance of a net loss and
  the range of results and drawdowns.

**Validation verdict** (all must hold; change them with `thresholds` in the request):

| Check | Default |
|---|---|
| Trades | at least 100 |
| Profit factor after costs | at least 1.2 |
| Profitable only before costs | fails |
| Maximum drawdown | at most 15% of capital |
| Sharpe after costs | at least 1.0 |
| Profitable in both the earlier and the later part | yes |
| Walk-forward out-of-sample net profit | above 0 |
| Monte Carlo chance of a net loss | at most 20% |

A pass means the rule cleared these checks on past data; it does not mean it will make money.
Past results do not predict future results. Use `--no-walk-forward` on the command line for a
quick look; a result without walk-forward cannot pass.

## Paper-trading journal

`GET /api/journal/{user_id}?days=30&mode=paper` gives each day's trades, wins, P&L before and
after charges, the running total and the drawdown, the totals in the same form as the
backtest, and your latest backtest next to it. At 15:35 IST the agent also sends a
`daily_summary` event. Run paper trading for a few weeks and compare it with the backtest
before thinking about live mode: paper fills are simulated at the signal price, so live
results will be somewhat worse.

## Run it

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
cp env.example .env        # then fill in JWT_SECRET and ENCRYPTION_KEY
set -a; . ./.env; set +a
uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
```

Run **one** process (`--workers 1`): the agents live in that process's memory.
The server will not start without a real `JWT_SECRET` and `ENCRYPTION_KEY`.

Tests: `TRADEAGENT_DEV=1 python -m pytest -q` (no broker or API key needed).

## Using it

1. `POST /api/auth/register` once. Sign-up then closes.
2. `POST /api/users/keys/{user_id}` with your Kite API key and today's Kite access token
   (and an Anthropic key only for AI mode), the watchlist (NSE symbols such as `RELIANCE`)
   and your limits. Keys are
   encrypted in the database and never sent back; leaving a key empty keeps the saved one.
   The Kite access token expires every day, so save a new one each morning.
3. `POST /api/agents/start/{user_id}`, then watch `/ws/{user_id}?token=<login token>`.
4. Approve with `POST /api/agents/approve/{user_id}` `{"signal_id": "..."}` (or reject).
5. History: `GET /api/signals/history/{user_id}`, `/api/signals/trades/{user_id}` and the journal.

Every route needs `Authorization: Bearer <login token>`, and the `user_id` in the path must
be your own.

## Changes the dashboard needs (stockbot.madcapmedia.in)

- Send `Authorization: Bearer <token>` on every request.
- Open the WebSocket with `?token=<token>`.
- Send `signal_id` when approving (the `awaiting_approval` event carries it); without it the
  newest waiting signal is approved.
- Watchlist and trading mode now come from the saved settings, not from the start request.
