# Trade agent (NEXUS) project log

Newest first. Numbers are marked **measured** (from a run) or **estimate**. Results on made-up prices
show only that the code works. They say nothing about future returns.

---

## 12 Dec 2026 · US settings form in the dashboard

**Built**
- *Settings → US portfolio (Interactive Brokers)*. The form groups the settings into:
  - switch and mode, and approval;
  - IB Gateway host, port, client id and account;
  - ETF list;
  - strategy: trend average, momentum, volatility window, target volatility, maximum per ETF, band, rebalance days;
  - group caps;
  - cash parking and buffer.
- Buttons: **Save**, **Test connection** (read only), **Backtest (IBKR prices)** and **Backtest (saved prices)**. Results are shown inline with a link to the backtest note.
- Switching to live opens a dialog. You must type `LIVE` before the save goes through. The port moves 4002 ↔ 4001 with the mode.
- An *Add a remittance (LRS)* box, with a warning when the yearly limit would be passed.
- A *US settings…* button on the US portfolio and Remittances notes, and an "Open US settings" command in the palette.
- Server-side range checks for the strategy values and tickers, on both settings and backtests. When only some group caps are sent through the API, the missing ones keep their defaults instead of being dropped.

**Bug fixed (existing, India form too)**
- Any live message from the server caused a refresh that redrew the Settings page and wiped what was being typed. A background refresh now leaves the Settings page alone.
- Saved key fields are now cleared after saving, and their placeholder shows "saved ✓".

**Checks**
- 141 tests passed (**measured**).
- Browser check on desktop (1440 px) and phone (390 px), no gateway running:
  - no console errors and no sideways scroll;
  - a bad ticker is caught;
  - typing survives a refresh;
  - the live dialog keeps its button disabled until `LIVE` is typed;
  - Test connection shows a clear "Cannot reach IB Gateway" message;
  - a remittance saves (**measured**).

---

## 12 Dec 2026 · Stage A: US ETF portfolio through Interactive Brokers (commit 95e86a5)

**Decision.** Stage A of the US plan runs on our own money, sent under LRS (up to USD 250,000 per person
per financial year). It uses an IBKR **cash** account and buys US-listed ETFs only:
- no borrowing;
- no short selling;
- no derivatives.

Crypto exposure comes only through US spot ETFs (IBIT, ETHA), capped at 15%. The India trading stays as it is.
Stage B, a GIFT City (IFSCA) fund for outside money, comes later.

**Built**
- **Strategy** (`app/us/strategy.py`): long-only trend following with volatility targeting.
  - Default ETFs: SPY, QQQ, IWM, EFA, EEM, TLT, IEF, GLD, DBC, VNQ, IBIT, ETHA. Idle cash goes into SGOV (T-bills).
  - An ETF is held while its close is above its 200-day average **and** it is up over 252 days.
  - Calmer ETFs get more weight. The portfolio is scaled to about 10% yearly volatility and is never above 100% invested.
  - Caps: 25% per ETF; crypto 15%, equity 70%, bonds 60%, real assets 40%.
  - Weekly rebalance with a 3% band. An exit can happen any day.
- **Costs** (`app/us/costs.py`): IBKR fixed pricing plus SEC and FINRA sale fees. These are **estimates**.
- **Backtest** (`app/us/backtest.py`):
  - The signal is taken on one close and traded at the next close, with whole shares and 0.03% slippage.
  - The cash part earns the SGOV return.
  - Metrics: CAGR, volatility, Sharpe, Sortino, maximum drawdown, Calmar, costs, turnover, year by year, and a comparison with holding SPY.
  - Walk-forward over 9 parameter sets (3 years of training, 1 year of testing).
  - Block Monte Carlo over 5-year paths.
  - Pass/fail checks:
    - at least 5 years of history;
    - Sharpe of 0.5 or more after costs;
    - maximum drawdown of 25% or less;
    - costs of 0.5% a year or less;
    - growth in both halves of the period;
    - walk-forward out-of-sample CAGR above 0 and Sharpe of 0.3 or more;
    - Monte Carlo chance of a loss of 20% or less.
- **IBKR adapter** (`app/us/ibkr.py`, library ib_async 3.1.0):
  - Connects to IB Gateway on the same machine (paper port 4002, live port 4001).
  - Reads dividend-adjusted daily closes, cached as CSV. A session still trading is never used.
  - Reads the account value and positions.
  - Places market-on-close orders tagged `nexus-us-…`.
  - Reads fills, with fees from `commissionAndFees`.
- **LRS guardrails** (`app/us/guard.py`):
  - Only whitelisted ETFs can be bought.
  - No selling more than is held.
  - Buys stay within cash plus same-batch sale proceeds, keeping a 1% buffer. Buys are cut down, never funded by margin.
  - Holdings stay at or below the account value.
  - One buy is at most 35% of the account value, and a day's batch at most 30 orders.
  - The account must match the mode: paper ids start with `DU`.
- **US market calendar** (`app/us/nyse.py`): holidays (including Good Friday, Juneteenth and the observed-day rules) and the 1 pm early closes.
- **Runner and scheduler** (`app/us/runner.py`), in New York time:
  - Close + 20 min: reconcile fills, save the account value, then make the plan for the next close.
  - Plans wait for approval by default. Automatic approval is allowed in paper. In live it also needs a passed backtest for the same settings and an explicit confirmation.
  - Close − 20 min: placement checks the kill switch, re-reads the account, recomputes share counts, re-runs the guardrails, and refuses to place if the app already has open orders.
  - Plans whose window has passed expire. Nothing is ever placed late.
  - If the gateway is down or data is late, the plan is blocked and retried every 15 minutes.
- **Database tables**: `us_settings` (kept apart from the India settings), `us_plans`, `us_orders` (unique order reference), `us_nav`, `remittances`.
- **API** `/api/us/*`: settings (switching to live needs `confirm_live`), connection test (read only), status, plans, approve, reject, plan-now, orders, account value history, backtest, remittances.
- **Remittance ledger**: totals by Indian financial year (April–March) against USD 250,000, with a warning before an entry goes over. No TCS amounts are computed; check with the bank.
- **Dashboard and Obsidian export**:
  - Notes: *US portfolio*, *US plans* (Approve and Reject buttons), *US backtests*, *Remittances (LRS)*, plus Home links.
  - US backtests are kept out of the India backtest notes.
- **Docs**: `docs/US-STAGE-A.md` covers IB Gateway setup, switching on, going live, and what is not tested.
- **Dependencies added**: numpy 2.4.6, ib_async 3.1.0.

**Bugs found and fixed while building**
- Walk-forward compounded the returns wrongly (`cumprod` of returns instead of 1 + return).
- A fold had a duplicated `test` key, so the test period was overwritten by its stats.
- The first version traded too often. On made-up prices it made 1,882 trades in 9 years and turnover was about 17.8× a year (**measured**). Weekly rebalancing and a 3% band brought this down to 741 trades and 9.7× (**measured**).
- The size cap also blocked selling a large position. It now applies to buys only.
- Plans for a session that had already passed could still be approved when the scheduler was off. They now expire.

**Checks**
- Full test suite: **140 passed** (**measured**).
- Browser check (Playwright, desktop 1440 px and phone 390 px, made-up data): no console errors, no security-policy violations, no sideways scroll. Approving from the plan note works. The Obsidian export has 68 files (**measured**).
- Backtest on made-up prices, 9 years: CAGR 7.0%, Sharpe 1.14, max drawdown 8.1%, costs 0.25% a year (**measured on synthetic data, not market data**).

**Not tested yet**
- A real IB Gateway, real IBKR market data and a real MOC order.
- A backtest on real prices.
- The macOS install.

**Next**
1. Install IB Gateway (paper) on the Mac Studio.
2. Run the connection test.
3. Run the backtest on real IBKR prices.
4. Approve paper plans for a few weeks before any remittance.
5. Optional: a dashboard form for the US settings. Today they are set through the API.

---

## Dec 2026 · NEXUS dashboard and install (commit cb0084f)
- Obsidian-style web dashboard at `/ui`. It uses plain JavaScript under a strict security policy and has these parts:
  - notes, folders and backlinks;
  - graph view;
  - command palette;
  - kill-switch dialog.
- Obsidian vault export (`/api/vault/{user}/export`) with `[[links]]`.
- Install for Mac Studio (launchd service, local-only on 127.0.0.1:8000) and Linux/GPU (Docker Compose). Guide in `docs/INSTALL.md`.
- Fixed:
  - Arrays printed with commas and `null` (new `fill()` helper).
  - Losses showed as "₹-x"; now "-₹x".
  - Pressing Enter in the command palette also submitted the kill-switch dialog.
  - The palette listed every command regardless of the search text.

## Dec 2026 · NEXUS v1 (commit d1a07dc)
- Revised master prompt (`docs/NEXUS-MASTER-PROMPT.md`) and architecture (`docs/ARCHITECTURE.md`).
- Validation gate: walk-forward, Monte Carlo and full metrics. Live trading needs a passed backtest.
- Kill switch that stays on across restarts, circuit breakers and duplicate protection.
- Hash-chained, append-only audit log with a verify check.
- Modes: always approve, semi-automatic, automatic.

## Dec 2026 · Step 2: fixed-rule strategy, backtest, paper journal (commit b0c84b0)
- EMA crossover on closed 5-minute candles, confirmed by VWAP and RSI, with an ATR stop and a reward/risk target.
- Backtest on Kite history with Zerodha charges (**estimates**).
- Daily paper journal.

## Dec 2026 · Step 1: login, saved keys, risk rules, order flow (commit ece9b11)
- Login with bcrypt (passlib does not work with bcrypt 5) and JWT.
- Keys encrypted with Fernet. The server refuses to start without `JWT_SECRET` and `ENCRYPTION_KEY`.
- Enforced risk rules, position sizing, India market hours and the order flow.

---

### Standing rules for this project
- Never print or commit secrets. Keys are typed only on the server or in the service's own form.
- Mark every number as measured or estimate.
- The IBKR password lives only in IB Gateway. The app never stores broker passwords.
- Start every trading change in paper mode. Live trading needs a passed backtest and an explicit confirmation.
