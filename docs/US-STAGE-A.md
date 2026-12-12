# Stage A: US ETF portfolio through Interactive Brokers

Your own money, sent under India's Liberalised Remittance Scheme (LRS), in an IBKR **cash** account.
No borrowing, no short selling, no options or futures. NEXUS enforces this in code (`app/us/guard.py`).

## What it does

* **Strategy** (`app/us/strategy.py`): a long-only trend and volatility-targeting ETF portfolio.
  * The default list is SPY, QQQ, IWM, EFA, EEM, TLT, IEF, GLD, DBC, VNQ, IBIT and ETHA.
  * Idle cash goes into SGOV (T-bills).
  * An ETF is held only while its close is above its 200-day average **and** it is up over the last year.
  * Calmer ETFs get more weight. The whole portfolio is scaled so its expected yearly swing is about 10%, and it is never more than 100% invested.
  * Caps: 25% per ETF, 15% crypto, 70% equity, 60% bonds, 40% real assets.
  * Positions are rebalanced once a week. An exit (trend broken) can happen on any day.
* **Timing** (all New York time):

  | When | What happens |
  |---|---|
  | Close + 20 min (about 02:00–03:00 India time) | Fills are reconciled, the account value is saved, and the plan for the next close is made. |
  | During your day | You approve or reject the plan in the dashboard (US portfolio → plan). |
  | Close − 20 min | Market-on-close (MOC) orders go in, if the plan is approved and the kill switch is off. Share counts are recomputed from the live account first. |

  A plan that is not approved in time expires, and nothing is placed late.
* **Backtest** (`app/us/backtest.py`):
  * It uses the same timing: the signal on one close, the trade at the next close.
  * Trades are in whole shares and include IBKR fixed-pricing commission plus SEC and FINRA fees. These fees are *estimates*. Slippage is 0.03%.
  * It also produces walk-forward, Monte Carlo and pass/fail checks, and a comparison with simply holding SPY.
* **Safety**:
  * The shared kill switch stops US orders too.
  * Every step is written to the hash-chained audit log.
  * Paper mode refuses a live account (IBKR paper ids start with `DU`), and live mode refuses a paper account.
  * The app only touches orders tagged `nexus-us-…`, and never places the same plan twice.

## Setting up IB Gateway (on the Mac Studio or the Linux box)

1. Open an IBKR account. Ask for a **cash** account, not margin. Use the paper account first: it comes free with every IBKR login.
2. Install **IB Gateway (stable)** from IBKR's website, then log in to your **paper** account. Your username and password go only into IB Gateway. NEXUS never sees them.
3. In IB Gateway, open *Configure → Settings → API → Settings* and set the following:
   * Tick *Enable ActiveX and Socket Clients*.
   * Socket port: **4002** for paper (4001 for live).
   * Tick *Allow connections from localhost only*.
   * Leave *Read-Only API* ticked while you test the connection. Untick it when you want orders placed.
4. IB Gateway logs out once a day, and every login needs two-factor confirmation on your phone. To keep it running, use IBKR's *auto restart* setting. Approve the weekly login on the IBKR mobile app.
5. Market data: daily closing prices for US ETFs need IBKR's US market data. The basic US bundle is enough. Check the current price in IBKR's Market Data Subscriptions page.

## Switching it on

Everything below is on the dashboard: **Settings → US portfolio (Interactive Brokers)**. The *US settings…* button on the US portfolio note takes you straight there.

1. Leave *Run the daily cycle* unticked. Set mode **paper** and port **4002**, then click **Save US settings**.
2. Click **Test connection**. It should show your `DU…` account, its value and your holdings. Nothing is placed.
3. Click **Backtest (IBKR prices)**. This downloads about 12 years of adjusted daily closes and runs the full check. The verdict appears under the buttons and in *US backtests*.
4. Tick *Run the daily cycle* and save. Plans then appear every evening in *US plans*. Approve them for a few weeks in paper.
5. Going live:
   * Fund the account under LRS.
   * Log IB Gateway in to the live account.
   * Choose mode **live**. The port changes to 4001 on its own.
   * Save, and type `LIVE` in the confirmation box.
   * Keep approval on *I approve each plan* at first. Automatic approval in live needs a passed backtest for the same settings, plus the extra tick box.

The form checks every value before saving: ticker format, and the ranges for days, percentages and caps. The server checks them again.
Add remittances in the *Add a remittance (LRS)* box on the same page.
The same settings can also be set through the API: `POST /api/us/settings/{you}`.

## The LRS ledger

`POST /api/us/remittances/{you}` with the date and amounts from your bank's advice. The *Remittances (LRS)* note then shows, for each financial year (April–March):
* the total sent;
* what is left of the USD 250,000 limit;
* a warning when an entry would go over the limit.

The limit counts every bank together. Banks collect TCS above a yearly threshold. Check the current rate, and how to claim it back, with your bank or tax adviser. This app does not compute tax.

## What is not tested

These tests use a fake IBKR, and the strategy tests use made-up prices. The following has **not** been run yet:
* a real IB Gateway;
* real market data;
* a real MOC order.

Run the paper account for at least a few weeks before putting money in. Past results, including backtests, do not predict future results.
