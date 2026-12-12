#!/bin/bash
# NEXUS on a Mac (Apple Silicon, e.g. Mac Studio): installs into ~/NEXUS and runs at login.
#   bash deploy/install-mac.sh          install or update
#   bash deploy/install-mac.sh remove   stop and remove the background service (keeps your data)
# Nothing here needs sudo. The dashboard is only reachable on this Mac (127.0.0.1:8000).
set -euo pipefail

LABEL="in.nexus.trade"
HOME_DIR="$HOME/NEXUS"
APP_DIR="$HOME_DIR/app"
DATA_DIR="$HOME_DIR/data"
LOG_DIR="$HOME/Library/Logs/NEXUS"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
SETTINGS_FILE="$HOME_DIR/nexus.env"
SRC="$(cd "$(dirname "$0")/.." && pwd)"

if [ "${1:-}" = "remove" ]; then
  launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
  rm -f "$PLIST"
  echo "Service removed. Your data is still in $DATA_DIR and settings in $SETTINGS_FILE."
  exit 0
fi

[ "$(uname)" = "Darwin" ] || { echo "This script is for macOS. On Linux use deploy/docker-compose.yml or setup.sh."; exit 1; }

PY=""
for p in python3.12 python3.11 /opt/homebrew/bin/python3.12 /opt/homebrew/bin/python3.11; do
  if command -v "$p" >/dev/null 2>&1; then PY="$(command -v "$p")"; break; fi
done
if [ -z "$PY" ]; then
  echo "Python 3.11 or 3.12 is needed. Install it with Homebrew:  brew install python@3.12"
  exit 1
fi
echo "Using $PY"

mkdir -p "$APP_DIR" "$DATA_DIR/candles" "$LOG_DIR"
rsync -a --delete --exclude ".venv" --exclude ".git" --exclude "data" --exclude "*.db" "$SRC/" "$APP_DIR/"

if [ ! -d "$HOME_DIR/venv" ]; then "$PY" -m venv "$HOME_DIR/venv"; fi
"$HOME_DIR/venv/bin/pip" install -q --upgrade pip
"$HOME_DIR/venv/bin/pip" install -q -r "$APP_DIR/requirements.txt"

if [ ! -f "$SETTINGS_FILE" ]; then
  umask 077
  JWT=$("$HOME_DIR/venv/bin/python" -c "import secrets; print(secrets.token_urlsafe(48))")
  KEY=$("$HOME_DIR/venv/bin/python" -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")
  cat > "$SETTINGS_FILE" <<EOF
# NEXUS settings. Keep this file private and backed up: without ENCRYPTION_KEY
# the saved broker keys cannot be read.
JWT_SECRET=$JWT
ENCRYPTION_KEY=$KEY
DATABASE_URL=sqlite+aiosqlite:///$DATA_DIR/nexus.db
CANDLE_CACHE_DIR=$DATA_DIR/candles
CORS_ORIGINS=http://127.0.0.1:8000,http://localhost:8000
EOF
  echo "Created $SETTINGS_FILE with new secrets (readable only by you)."
fi

cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array>
    <string>$HOME_DIR/venv/bin/uvicorn</string><string>app.main:app</string>
    <string>--host</string><string>127.0.0.1</string><string>--port</string><string>8000</string>
    <string>--workers</string><string>1</string>
  </array>
  <key>WorkingDirectory</key><string>$APP_DIR</string>
  <key>EnvironmentVariables</key><dict><key>NEXUS_ENV_FILE</key><string>$SETTINGS_FILE</string></dict>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG_DIR/nexus.log</string>
  <key>StandardErrorPath</key><string>$LOG_DIR/nexus.log</string>
</dict></plist>
EOF

launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
sleep 3
if curl -fsS http://127.0.0.1:8000/health >/dev/null; then
  echo "NEXUS is running: open http://127.0.0.1:8000"
else
  echo "NEXUS did not answer yet. Look at the log: tail -f $LOG_DIR/nexus.log"
fi
echo "Keep the Mac awake during market hours: System Settings > Energy > Prevent automatic sleeping."
