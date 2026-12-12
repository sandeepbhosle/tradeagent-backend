# Installing NEXUS on the Mac Studio or the GPU machine

## Which machine?

**The Mac Studio** is the better home today: quiet, low power, always on, and far more than
fast enough. Nothing in NEXUS uses a GPU — the rules, the backtests and the dashboard are
ordinary CPU work (a 5-stock, 200-day validation takes about a minute on a laptop-class CPU,
estimated). A GPU would only matter if you later add machine-learning models, and even then
only for training.

Use the GPU machine if it is the one that is always on and backed up. Either works.

## Before going live from home: the static IP question

SEBI's retail algo rules, as brokers implement them, ask for API orders to come from a
registered static IP. Most home connections do not have one. Before any live order, ask
Zerodha what they need from you and either get a static IP from your ISP or keep live order
placement on a small server with one. Paper trading and backtests do not need this.
(This is my understanding of the rules; confirm the current requirement with Zerodha.)

## Mac Studio

```bash
brew install python@3.12          # once, if Python 3.11/3.12 is not installed
git clone <this repository> nexus && cd nexus
bash deploy/install-mac.sh
```

The script:
- copies the app to `~/NEXUS/app` and installs it in its own Python environment;
- creates `~/NEXUS/nexus.env` with new secrets, readable only by you (back this file up —
  without its `ENCRYPTION_KEY` your saved broker keys cannot be read);
- keeps your data in `~/NEXUS/data` (database and downloaded candles);
- starts NEXUS now and at every login, restarting it if it stops;
- serves the dashboard at **http://127.0.0.1:8000** on that Mac only.

Then:
1. Open http://127.0.0.1:8000, create the owner account (sign-up then closes).
2. Settings: Kite API key, today's access token, watchlist, limits. Save a new access token
   every morning (Kite tokens expire daily).
3. Run a backtest from Home. Start the agent in paper mode.

Keep the Mac awake in market hours: System Settings → Energy → *Prevent automatic sleeping
when the display is off*.

Update: `git pull && bash deploy/install-mac.sh`. Remove the service: `bash deploy/install-mac.sh remove`.
Logs: `tail -f ~/Library/Logs/NEXUS/nexus.log`.

## GPU machine (Linux)

With Docker:

```bash
git clone <this repository> nexus && cd nexus
cp env.example deploy/nexus.env      # fill in JWT_SECRET and ENCRYPTION_KEY (commands are in the file)
docker compose -f deploy/docker-compose.yml up -d --build
```

Without Docker: `setup.sh` installs it as a systemd service (edit its domain first).

## Using it from your phone or another computer

The dashboard is bound to the machine itself on purpose. To reach it from your phone, install
**Tailscale** on both (free for personal use) and open `http://<machine-name>:8000` over it, or
use an SSH tunnel. Do not open port 8000 on your router: this dashboard can stop and start
trading.

## Backups

Back up `~/NEXUS/nexus.env` and `~/NEXUS/data/` (Time Machine covers both on a Mac). The
database holds your history, settings and audit log; the env file holds the key that unlocks
your saved broker keys.

## What I could not test here

The install script and Docker files were written in a Linux container without macOS or a
Docker daemon; run them and tell me what they print if anything fails.
