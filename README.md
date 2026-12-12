# TradeAgent backend

A personal intraday assistant for one Zerodha account. During market hours it watches the
stocks on your watchlist, asks Claude for a BUY / SELL / HOLD view every few minutes, checks
the answer against fixed rules, sizes the trade by rule, and waits for your approval.
Paper trading is the default. Live trading always needs your approval on every trade.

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

Live order flow: LIMIT entry -> wait for the fill (cancelled after 180 s) -> only then the
SL-M stop-loss -> exit at the target -> square-off. If the stop-loss order fails, the
position is closed at once. Positions you open yourself in Kite are never touched.

The AI never chooses the quantity. Its answer comes back in a fixed format; a refusal, a
cut-off or an unreadable answer counts as HOLD. There is no AI call when no trade could
be taken (market closed, loss limit, positions full), so nothing is spent then.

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
2. `POST /api/users/keys/{user_id}` with your Anthropic key, Kite API key and today's Kite
   access token, the watchlist (NSE symbols such as `RELIANCE`) and your limits. Keys are
   encrypted in the database and never sent back; leaving a key empty keeps the saved one.
   The Kite access token expires every day, so save a new one each morning.
3. `POST /api/agents/start/{user_id}`, then watch `/ws/{user_id}?token=<login token>`.
4. Approve with `POST /api/agents/approve/{user_id}` `{"signal_id": "..."}` (or reject).
5. History: `GET /api/signals/history/{user_id}` and `/api/signals/trades/{user_id}`.

Every route needs `Authorization: Bearer <login token>`, and the `user_id` in the path must
be your own.

## Changes the dashboard needs (stockbot.madcapmedia.in)

- Send `Authorization: Bearer <token>` on every request.
- Open the WebSocket with `?token=<token>`.
- Send `signal_id` when approving (the `awaiting_approval` event carries it); without it the
  newest waiting signal is approved.
- Watchlist and trading mode now come from the saved settings, not from the start request.
