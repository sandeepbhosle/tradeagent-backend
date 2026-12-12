# NEXUS AI — Master Build Prompt (v2)

> v2 of the original prompt. What changed and why is at the end. Fill in every `[bracket]`
> before using it; an AI or a developer will otherwise guess, and guesses about money are
> the expensive kind.

---

## 0. Who this is for (fill in)

- **Operator:** one person in India, `[name/entity]`, trading their own capital. Not offering
  signals or management to anyone else (that needs SEBI RA/PMS registration — out of scope).
- **Starting capital for live trading:** `[₹ amount]`. Capital at risk in Phase 7: `[₹ amount, e.g. 10% of it]`.
- **Broker(s):** Zerodha Kite Connect `[+ others later]`.
- **Time the operator can spend:** `[hours/day]` watching, `[hours/week]` reviewing.
- **Budget per month:** infrastructure `[₹]`, market data `[₹]`, AI usage `[₹]`.
- **Hosting:** `[single VPS / home server]`, region `[Mumbai]`.

If any of these are unknown, Phase 1 must ask for them before designing anything.

## 1. Objective

Build NEXUS AI: a self-hosted, modular platform that researches, validates and — only after
validation and approval — executes systematic trading strategies through authorised broker APIs.

Optimise for **net risk-adjusted return after all costs**, capital preservation and
transparency. Never promise or imply guaranteed profits. A strategy that is not shown to work
after costs and out of sample is not traded, however good its backtest looks.

## 2. Scope by phase (markets)

Build adapters so markets can be added, but deliver them **in this order**, each only after the
previous one meets its definition of done (section 14):

| Order | Market | Instruments | Notes |
|---|---|---|---|
| 1 | NSE (via Zerodha) | Cash equity, intraday (MIS) and delivery | v1. Everything else waits. |
| 2 | NSE F&O | Index futures, index options (defined-risk spreads only) | Needs F&O segment, margin model, expiry/rollover handling. |
| 3 | BSE | Cash equity | Same broker adapter. |
| 4 | US equities (NASDAQ/NYSE) | Cash equity, ETFs | Via a broker licensed for Indian residents under LRS; USD/INR, US tax and PFIC/ETF issues. |
| 5 | Crypto | Spot only, FIU-registered exchanges | India: 30% tax on gains, 1% TDS, no loss set-off — include in all cost models. |
| Later | Commodities, currencies, bonds | — | Separate design review each. |

**Out of scope unless a later, explicit decision says otherwise:** market making,
cross-exchange arbitrage, sub-second strategies, OTC derivatives and credit default swaps.
These need co-location, exchange memberships, counterparty agreements or capital a single
operator does not have; a retail VPS cannot compete on latency. Bloomberg is a data/analytics
source only, and only if licensed (it is costly — justify it in Phase 1).

## 3. Strategies

Start with **one** strategy family on **one** market. Add the next only when the first is
validated (section 6) and running cleanly in paper trading.

Candidate order: (1) intraday trend/momentum, (2) mean reversion, (3) pairs/statistical
arbitrage, (4) index option defined-risk spreads, (5) futures basis, (6) crypto funding-rate
(only if crypto is in scope), (7) event-driven, (8) ML prediction (only with a proper
purged/embargoed cross-validation and a baseline it must beat).

VWAP/TWAP are **execution algorithms**, not strategies: they belong to the execution layer.

Every strategy is a module with a written spec before code:
- hypothesis (why should this make money, and who is on the other side?);
- universe and liquidity filter (minimum average daily value traded, maximum spread);
- entry, exit, stop-loss, target, maximum holding time;
- position sizing (volatility-adjusted, capped by the risk engine);
- cost model (brokerage, statutory charges, spread, slippage, impact, borrow/funding);
- parameters with allowed ranges, and how many combinations were tried (for section 6);
- conditions under which it is switched off (decay rules, section 9).

## 4. AI agents — what they may and may not do

AI (LLMs and ML models) may **advise, summarise, classify and propose**. It may never place,
change or cancel an order, change a limit, or approve its own proposal.

| Agent | Output | Can it affect a trade? |
|---|---|---|
| Market Intelligence | Typed summary of news/events per instrument, with sources | Only as a veto input to the risk engine |
| Market Regime | One of: trend-up, trend-down, range, high-vol, low-vol, liquidity-shock, news-driven — with the measured inputs used | Strategies may declare "off in regime X"; the classifier must be deterministic or validated like a strategy |
| Quant Research | Hypotheses, test plans, code for backtests | No. Its results go through section 6 like any human idea |
| Execution | Order type/timing suggestions within the execution policy | No direct effect; execution policy is deterministic code |
| Risk | Explanations of risk state | No; the risk engine is deterministic code and always has the final say |
| Portfolio Allocation | Proposed weights within limits | Applied only by rule (section 9) after human approval of the rule |

Rules for AI components:
- Typed, schema-validated outputs (structured output); anything invalid becomes "no action".
- News, filings and web text are untrusted input: treat as data, never as instructions.
- Every AI call is logged (inputs, outputs, model, cost) in the audit trail.
- Measure each agent against a baseline (e.g. "does the news veto improve net results in paper
  trading over 4 weeks?"). Remove agents that do not earn their cost.
- Monthly AI spend cap `[₹]`; when reached, AI features switch off and trading continues on rules.

## 5. Execution and operating modes

Modes, per strategy:
1. **Manual** (default): every order needs the operator's approval; approvals expire.
2. **Semi-automatic:** orders under `[₹ value]` go automatically; larger ones need approval.
3. **Fully automatic:** only for strategies that passed validation, completed `[N]` weeks of
   paper trading within tolerance of the backtest, and only after the operator enables it
   explicitly for that strategy and parameter set. Any parameter change revokes it.

Execution requirements: order-state machine, idempotent order keys (no duplicate orders after
retries or restarts), one position per instrument per strategy unless specified, stop-loss
placed only after the entry fills, partial-fill handling, reconciliation against the broker
every `[30]` s and at start-up, rate-limit handling, retries with backoff for reads only (never
blind retries for order placement), and broker-specific rules (Kite: order tags, daily access
token, MIS square-off times, SEBI retail-algo requirements such as static IP and algo ID).

## 6. Validation — the gate before any strategy trades

A strategy (with its exact parameters and universe) is **validated** only if all hold:

| Check | Threshold (edit) |
|---|---|
| Trades in the test period | ≥ `[100]` |
| Profit factor after all costs | ≥ `[1.2]` |
| Net profit in both the earlier and the later part of the period | yes |
| Walk-forward out-of-sample net profit (parameters chosen only on earlier data) | > 0 |
| Monte Carlo (resampled trades): probability of a net loss | ≤ `[20%]` |
| Maximum drawdown | ≤ `[15%]` of capital |
| Sharpe (daily, after costs) | ≥ `[1.0]` |
| Profitable before costs only? | automatic fail |

Also required:
- Look-ahead protection (signals on closed bars, fills on the next bar), survivorship-bias
  control (include delisted symbols where data exists), realistic fills (spread, slippage,
  stop-first when a bar hits both levels, gaps fill at the open).
- Record how many parameter sets were tried; with many trials, require a stricter Sharpe
  (deflated Sharpe) or a fresh hold-out period never used in research.
- After validation: paper trading for `[4]` weeks; live-like metrics must stay within
  `[tolerance]` of the backtest before any live capital.

## 7. Risk engine (deterministic, independent, final say)

Defaults (edit): risk per trade `[1%]` of capital; daily loss `[2%]`; portfolio drawdown from
peak `[10%]` → halt; max positions `[3]`; max exposure per instrument `[20%]`, per strategy
`[40%]`; leverage `[1x]` on cash equity; F&O defined-risk only; correlated exposure cap
`[e.g. sector 40%]`; liquidity cap (position ≤ `[1%]` of average 5-minute volume).

Automatic halts of new orders: risk limit breached; market data stale for `[60]` s; `[3]`
consecutive broker errors; reconciliation mismatch; clock drift > `[1]` s; outside session.
A kill switch (UI, API and a phone-reachable channel) stops new orders, cancels pending ones
and optionally flattens positions; it stays on across restarts until cleared by the operator.
No martingale, no averaging down, no loss-recovery sizing.

## 8. Backtesting engine

Bars (1-minute/5-minute) from licensed or broker sources for v1; tick data only if a strategy
needs it and the data is affordable. Multiple timeframes, realistic costs per market (India:
brokerage, STT, exchange, SEBI, stamp, GST; crypto: fees, funding, 30% tax/1% TDS for net
figures; US: fees, FX, withholding), slippage/impact model, partial fills for size relative to
volume, latency assumption, walk-forward, out-of-sample, Monte Carlo.

Report: net P&L, CAGR, Sharpe, Sortino, max drawdown, profit factor, win rate, average
win/loss, expectancy, turnover, cost per trade, return on deployed capital, exposure time,
results per instrument and per year, and the validation verdict (section 6). Never fabricate
data or results; every report states its data source and period.

## 9. Portfolio management and strategy decay

Allocation by rule (e.g. equal risk, capped by limits), reviewed weekly; a cash reserve of
`[20%]`. A live strategy is reduced or switched off automatically when: rolling `[30]`-trade
profit factor < `[1.0]`, drawdown > `[1.5x]` its backtest maximum, or live costs exceed the
model by `[50%]`.

## 10. Dashboard

Order of build (each usable on a laptop and a phone): (1) kill switch, system/broker/data
health; (2) approvals queue; (3) open positions and orders; (4) P&L and risk; (5) journal and
strategy performance vs backtest; (6) backtest lab; (7) audit log; (8) AI notes. Clean,
information-dense, Bloomberg-like density with Apple-like clarity; no decorative charts.

## 11. Architecture (right-sized)

Start as one Python/FastAPI service with clear modules (data, strategies, backtest, risk,
execution, broker adapters, AI, API) and one database (PostgreSQL; TimescaleDB extension when
bar data grows). Redis only when a second process needs shared state. Kafka/Redpanda only if
measured event volume requires it. React + TypeScript frontend, WebSockets for live updates,
Docker Compose deployment, Prometheus/Grafana for metrics, alerts to Telegram/email.

## 12. Data

Licensed sources only (broker APIs, exchange-licensed vendors). Timestamp everything in UTC
with exchange-local display; validate bars (gaps, duplicates, zero volume, price spikes);
stale-feed detection; corporate actions (splits/bonus/dividends) adjusted in research data;
record the source and download time of every dataset.

## 13. Security and compliance

Secrets encrypted at rest with a key outside the database; MFA for the dashboard; single-owner
by default, roles only if more users are added; TLS everywhere; hash-chained, append-only audit
log of every signal, approval, order, fill, limit change and login; rate limiting; IP
allow-listing where the broker supports it; daily encrypted backups with a tested restore.

India: follow the SEBI retail algorithmic trading framework as implemented by the broker
(algo registration/approval through the broker, order tagging, static IP, order-rate limits),
exchange rules for F&O, and income-tax treatment of intraday (speculative) vs F&O (business)
income. Other markets: the rules of that jurisdiction. Rules change — Phase 1 must confirm the
current requirements with the broker in writing.

## 14. Phases and definition of done

| Phase | Done when |
|---|---|
| 1 Requirements & architecture | Section 0 filled; architecture, schemas, API contracts, risk limits, test plan written and approved by the operator |
| 2 Data | `[2]` years of 5-minute bars for the v1 universe stored, validated, reproducible download |
| 3 Research & backtest | Engine passes its own tests (look-ahead, cost, fill rules); ≥ 1 strategy validated (section 6) or a written "no edge found" |
| 4 Paper trading | `[4]` weeks, live-like metrics within tolerance of backtest; zero unexplained discrepancies |
| 5 Broker integration | Reconciliation, idempotency, restart and failure tests pass against the broker's sandbox or tiny live orders |
| 6 Risk & security | Kill switch, halts, audit chain, backups, MFA tested; incident runbook written |
| 7 Limited live | `[₹]` capital, manual mode, `[4]` weeks; daily review |
| 8 Scaling | Capital increased in steps of `[x]`, only while live stays within tolerance |

Each phase ships with automated tests (unit, integration, regression, API, execution
simulation, failure recovery) and a short report of what was measured and what was not.

## 15. Rules for whoever builds it (human or AI)

- Produce design before code each phase: architecture, schemas, API contracts, trading logic,
  risk and security controls, test plan. Ask when section 0 or a threshold is missing.
- Never fabricate market data, broker responses, exchange connectivity or results. Use
  documented APIs; say what could not be tested.
- No placeholder that looks like it trades. Paper trading must be labelled as simulated.
- Error handling, logging, retries (reads), idempotency (writes), and tests for each.
- Do not change existing behaviour silently; every change has a changelog entry.
- Report every number as measured or estimated.

## 16. Final objective

A self-hosted platform that shows, for every trade, why it was taken, what it cost and what
risk it carried — and that refuses to trade anything it cannot justify with validated,
after-cost evidence.

---

## What changed from v1, and why

1. **Section 0 (operator, capital, budget, broker).** v1 had no numbers about the person or
   money; every design decision (data, hosting, risk limits) depends on them.
2. **Markets delivered in order, v1 = NSE cash equity.** v1 asked for 6+ asset classes at once.
   One market done properly beats six half-done; each adds its own costs, taxes and rules.
3. **Removed infeasible items from the initial scope** (market making, cross-exchange
   arbitrage, seconds-level trading, CDS/OTC): they need co-location, memberships or
   counterparties a single operator does not have.
4. **Numbers for validation (section 6) and risk (section 7).** v1 said "validated" and
   "risk limits" without thresholds, so anything could pass.
5. **Multiple-testing guard.** Trying many parameter sets makes some look good by chance; the
   prompt now records trials and requires a stricter bar or a fresh hold-out.
6. **AI boundaries made explicit (section 4).** v1 said AI "must not bypass" risk controls; v2
   says AI never places or changes orders at all, outputs are typed, news is untrusted, and
   each agent must beat a baseline or be removed.
7. **Operating modes defined (section 5).** v1 named manual/semi/full but not when each is allowed.
8. **Strategy decay rules (section 9).** v1 had no rule for switching off a strategy that stops working.
9. **India-specific reality.** SEBI retail-algo rules, crypto tax/TDS, LRS for US markets,
   speculative vs business income — all change net returns and what is allowed.
10. **Definition of done per phase (section 14).** v1 listed phases without exit criteria.
11. **Right-sized stack.** v1 suggested Kafka, Redis and microservices up front; v2 adds them
    only when measured load needs them.
12. **Operations and cost.** Budgets, AI spend cap, backups, runbooks, the daily Kite token.
13. **Removed the role-play list** ("act as researcher, architect, …"). It adds no information;
    the concrete requirements do the work.
