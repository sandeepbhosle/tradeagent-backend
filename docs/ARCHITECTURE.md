# NEXUS AI — Architecture (Phase 1)

Status of each part against the master prompt (`docs/NEXUS-MASTER-PROMPT.md`).
"Built" means code plus tests in this repository; nothing has yet been run against a live
broker account.

## Shape

One FastAPI service, one database, modules with one job each. Split into services only when a
measured need appears (a second process, load, or separate deployment).

```
             ┌──────────────── API (FastAPI) + WebSocket ───────────────┐
 dashboard ──┤ auth · settings · agents · backtest · journal · risk · audit│
             └───────────┬─────────────────────────────────┬─────────────┘
                         │                                 │
          ┌──────────────▼──────────────┐      ┌───────────▼───────────┐
          │ Agent worker (per operator) │      │ Research               │
          │  schedule → strategy        │      │  history (Kite, cache) │
          │  → risk engine (veto)       │      │  backtest · walk-fwd   │
          │  → approval / mode          │      │  Monte Carlo · validate│
          │  → execution (order states) │      └───────────┬───────────┘
          └───────┬─────────────┬───────┘                  │
                  │             │                          │
        ┌─────────▼───┐  ┌──────▼──────┐          ┌────────▼────────┐
        │ Broker       │  │ Store +     │          │ Strategy (same  │
        │ adapters     │  │ audit chain │◄─────────┤ code in live and│
        │ Live / Paper │  │ (database)  │          │ backtest)       │
        └──────────────┘  └─────────────┘          └─────────────────┘
```

## Modules

| Module | File(s) | Job | Status |
|---|---|---|---|
| Config | `app/config.py` | Secrets from env; refuse to start without them | Built |
| Auth | `app/security.py`, `app/api/auth.py` | Single owner, bcrypt, JWT | Built (MFA: not yet) |
| Settings & keys | `app/api/users.py` | Encrypted broker/AI keys, trading settings | Built |
| Strategy | `app/trading/strategy.py` | EMA/VWAP/RSI trend rule, ATR stop | Built (1 strategy) |
| Rules & sizing | `app/trading/rules.py` | IST session, sizing, per-day risk | Built |
| Risk engine | `app/trading/risk_engine.py` | Kill switch, circuit breakers, portfolio drawdown halt | Built in this revision |
| Execution | `app/agents/worker.py` | Order states, stop after fill, square-off, reconciliation | Built (Kite only) |
| Broker adapters | `app/trading/broker.py` | Kite (live), Paper | Built (NSE cash only) |
| Charges | `app/trading/charges.py` | Zerodha intraday estimate | Built (rates to confirm) |
| History | `app/trading/history.py` | Kite 5-minute bars, monthly cache, CSV | Built |
| Backtest | `app/trading/backtest.py` | Next-bar fills, stop-first, costs, limits | Built |
| Validation | `app/trading/validation.py` | Metrics, walk-forward, Monte Carlo, pass/fail gate | Built in this revision |
| Journal | `app/trading/journal.py` | Daily paper/live results vs backtest | Built |
| Audit | `app/trading/audit.py` | Append-only, hash-chained event log | Built in this revision |
| AI | `app/trading/decision.py` | Optional signal source, typed output | Built; to become veto/explain only (step 3) |
| Alerts | `app/services/notifier.py` | Telegram/WhatsApp | Exists, not wired to approvals yet |
| Dashboard | separate repository | — | Needs updating for login, approvals, kill switch |

## Data model (tables)

| Table | Purpose | Key columns |
|---|---|---|
| `users` | Operator account | id, email, hashed_password |
| `user_keys` | Encrypted keys + settings JSON | user_id, *_enc, trade_config_json |
| `signals` | Every actionable signal and its outcome | id, user_id, symbol, action, entry/sl/target, qty, status |
| `trades` | Positions from entry to exit | id, signal_id, mode, side, qty, prices, pnl, charges, status |
| `backtests` | Saved backtest + validation results | id, user_id, request_json, result_json, params_hash, passed |
| `risk_state` | Kill switch and halts, persisted | user_id, halted, reason, updated_at |
| `audit_events` | Hash-chained log | seq, user_id, kind, payload_json, prev_hash, hash, created_at |

## API contracts (all need `Authorization: Bearer`; `{user_id}` must be the caller)

| Method & path | Body / query | Returns |
|---|---|---|
| POST `/api/auth/register`, `/login` | email, password | token, user_id |
| POST `/api/users/keys/{uid}` | keys + settings | status |
| GET `/api/users/keys/{uid}` | — | which keys are saved, settings |
| POST `/api/agents/start|stop/{uid}` | — | status |
| POST `/api/agents/approve|reject/{uid}` | signal_id | result |
| GET `/api/agents/status/{uid}` | — | positions, pending, P&L, halts |
| POST `/api/risk/kill/{uid}` | reason, flatten | risk state |
| POST `/api/risk/resume/{uid}` | — | risk state |
| GET `/api/risk/{uid}` | — | risk state, breakers |
| POST `/api/backtest/{uid}` | symbols, start, end, strategy, walk_forward | summary, validation |
| GET `/api/backtest/{uid}[/{id}]` | — | list / full result |
| GET `/api/journal/{uid}` | days, mode | daily results vs latest backtest |
| GET `/api/audit/{uid}` | limit, verify | events, chain check |
| WS `/ws/{uid}?token=` | start/stop/approve/reject | events |

## Trading logic (v1)

Signal (closed 5-minute bar) → risk engine checks (kill switch, breakers, session, daily loss,
portfolio drawdown, positions, one position per symbol) → sizing (risk % of capital, capped)
→ mode (manual approval / semi-auto under a value / full auto only if validated and enabled)
→ LIMIT entry → stop after fill → target/stop/square-off → charges → journal → audit.

## Security controls

Built: encrypted keys, refuse-to-start without secrets, owner-only routes, WebSocket token,
bcrypt, sign-up closed after the owner, audit chain, kill switch.
Not yet: MFA, IP allow-listing, backups, rate limiting on login, TLS (done by nginx in deploy).

## Test plan

Unit (rules, strategy, charges, metrics), engine (fills, limits, walk-forward, Monte Carlo),
worker (order flow with a fake broker, breakers, kill switch, modes, duplicates), API (auth,
ownership, validation gate, audit verification). Not testable here: real Kite orders and data,
SEBI algo registration flow, network failures against the real broker.

## Gaps against the master prompt (next phases)

Phase 2: 2 years of bars stored and validated. Phase 3: a validated strategy (or "no edge").
Step 3: Telegram approvals, AI as veto/explainer only. Then MFA, backups, dashboard rebuild,
second strategy family, F&O adapter. Multi-market, Bloomberg and crypto only per the order in
the master prompt.
