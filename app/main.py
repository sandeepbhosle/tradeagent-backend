"""
TradeAgent backend (FastAPI).
Run with ONE process: uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
"""

import json
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, status
from fastapi.middleware.cors import CORSMiddleware

from pathlib import Path

from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.api import agents, alerts, auth, billing, research, risk, signals, us, users, vault
from app.config import get_settings
from app.models.database import init_db
from app.security import user_id_from_token
from app.state import agent_manager, us_service, ws_hub

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s - %(message)s")
logger = logging.getLogger("tradeagent")


async def _start_us_loops():
    """Restart the US portfolio loop for everyone who had it switched on."""
    import json as _json

    from sqlalchemy import select

    from app.models.database import UsSettings, session_factory
    async with session_factory()() as s:
        rows = (await s.execute(select(UsSettings))).scalars().all()
    for row in rows:
        if _json.loads(row.settings_json or "{}").get("us_enabled"):
            us_service.start(row.user_id)


@asynccontextmanager
async def lifespan(app: FastAPI):
    get_settings()          # fails fast on a missing JWT_SECRET / ENCRYPTION_KEY
    await init_db()
    await _start_us_loops()
    yield
    await us_service.stop_all()
    await agent_manager.stop_all()


app = FastAPI(title="TradeAgent API", version="2.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_settings().cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(auth.router,    prefix="/api/auth",    tags=["Auth"])
app.include_router(users.router,   prefix="/api/users",   tags=["Users"])
app.include_router(agents.router,  prefix="/api/agents",  tags=["Agents"])
app.include_router(billing.router, prefix="/api/billing", tags=["Billing"])
app.include_router(signals.router, prefix="/api/signals", tags=["Signals"])
app.include_router(alerts.router,  prefix="/api/alerts",  tags=["Alerts"])
app.include_router(research.router, prefix="/api",        tags=["Backtest and journal"])
app.include_router(risk.router,     prefix="/api",        tags=["Risk and audit"])
app.include_router(vault.router,    prefix="/api",        tags=["Notes and vault"])
app.include_router(us.router,       prefix="/api/us",     tags=["US portfolio (IBKR)"])

UI_DIR = Path(__file__).parent / "ui"
app.mount("/ui", StaticFiles(directory=UI_DIR, html=True), name="ui")


@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/ui"):
        # The dashboard loads only its own files and talks only to this server.
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
            "connect-src 'self' ws: wss:; frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Cache-Control"] = "no-cache"
    return response


@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: str):
    """Live updates. The dashboard connects to /ws/{user_id}?token=<login token>."""
    if user_id_from_token(websocket.query_params.get("token")) != user_id:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return
    await ws_hub.connect(user_id, websocket)
    try:
        while True:
            try:
                msg = json.loads(await websocket.receive_text())
            except (ValueError, TypeError):
                continue
            action = msg.get("action") if isinstance(msg, dict) else None
            if action == "start_agent":
                try:
                    await agent_manager.start_agent(user_id)
                except ValueError as e:
                    await ws_hub.send(user_id, {"event": "agent_error", "data": {"message": str(e)}})
            elif action == "stop_agent":
                await agent_manager.stop_agent(user_id)
            elif action == "approve_signal":
                ok, message = await agent_manager.approve(user_id, msg.get("signal_id"))
                await ws_hub.send(user_id, {"event": "approval_result", "data": {"ok": ok, "message": message}})
            elif action == "reject_signal" and msg.get("signal_id"):
                await agent_manager.reject(user_id, msg["signal_id"])
            elif action == "kill":
                state = await agent_manager.kill(user_id, str(msg.get("reason") or "Kill switch pressed")[:300],
                                                 bool(msg.get("flatten")))
                await ws_hub.send(user_id, {"event": "risk_halted", "data": state})
    except WebSocketDisconnect:
        ws_hub.disconnect(user_id)


@app.get("/health")
async def health():
    return {"status": "ok", "app": "TradeAgent API", "active_agents": agent_manager.count()}


@app.get("/")
async def root():
    return RedirectResponse("/ui/")
