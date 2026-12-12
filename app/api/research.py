"""Backtests and the paper-trading journal."""

import json
import logging
import os
from datetime import date, timedelta
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import Backtest, User, get_session
from app.security import current_user, same_user
from app.trading import backtest, history, journal, validation
from app.trading import audit as audit_mod

logger = logging.getLogger("tradeagent.research")
router = APIRouter()

MAX_SYMBOLS = 5
MAX_DAYS = 200
CACHE_DIR = Path(os.getenv("CANDLE_CACHE_DIR", "data/candles"))


class BacktestRequest(BaseModel):
    symbols: list[str] = Field(default_factory=list, max_length=MAX_SYMBOLS)   # empty: the saved watchlist
    start: date
    end: date
    strategy: dict = Field(default_factory=dict)                               # empty: the saved strategy settings
    slippage_pct: float = Field(0.02, ge=0, le=1)
    walk_forward: bool = True
    train_days: int = Field(60, ge=10, le=150)
    test_days: int = Field(20, ge=5, le=60)
    thresholds: dict = Field(default_factory=dict)                             # override the validation thresholds


_pool = None


def _process_pool():
    """Backtests are CPU work: run them in another process so live trading never waits."""
    global _pool
    if _pool is None:
        from concurrent.futures import ProcessPoolExecutor
        _pool = ProcessPoolExecutor(max_workers=1)
    return _pool


@router.post("/backtest/{user_id}")
async def run_backtest(user_id: str, req: BacktestRequest, user: User = Depends(current_user),
                       session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    if req.end < req.start or (req.end - req.start).days > MAX_DAYS:
        raise HTTPException(400, f"Pick an end date after the start, at most {MAX_DAYS} days apart")
    if req.end >= date.today() + timedelta(days=1):
        raise HTTPException(400, "The end date is in the future")
    from app.api.users import load_agent_config
    try:
        cfg = await load_agent_config(session, user.id)
    except ValueError as e:
        raise HTTPException(400, str(e))
    symbols = [s.strip().upper() for s in (req.symbols or cfg.get("watchlist", [])) if s.strip()][:MAX_SYMBOLS]
    if not symbols:
        raise HTTPException(400, "Name the stocks, or save a watchlist first")
    if not (cfg.get("kite_api_key") and cfg.get("kite_access_token")):
        raise HTTPException(400, "Save your Kite API key and today's access token first: the candles come from Kite")

    from kiteconnect import KiteConnect
    kite = KiteConnect(api_key=cfg["kite_api_key"])
    kite.set_access_token(cfg["kite_access_token"])
    try:
        candles = await history.from_kite(kite, symbols, req.start, req.end, CACHE_DIR)
    except ValueError as e:
        raise HTTPException(400, str(e))
    except Exception as e:
        logger.warning(f"candle download failed: {type(e).__name__}")
        raise HTTPException(502, f"Could not download candles from Kite ({type(e).__name__}). Is today's access token saved?")

    import asyncio
    bt_cfg = backtest.BacktestConfig.from_settings({**cfg, "slippage_pct": req.slippage_pct}, req.strategy or cfg.get("strategy"))
    result = await asyncio.get_running_loop().run_in_executor(
        _process_pool(), validation.full_report, candles, bt_cfg, validation.Thresholds.from_dict(req.thresholds),
        req.walk_forward, req.train_days, req.test_days)
    result["trades"] = result["trades"][-1000:]
    passed = bool(result["validation"]["passed"])
    row = Backtest(user_id=user.id, request_json=req.model_dump_json(), result_json=json.dumps(result),
                   params_hash=result["params_hash"], passed=passed)
    session.add(row)
    await session.commit()
    await audit_mod.append(user.id, "backtest", {"id": row.id, "symbols": result["symbols"], "params_hash": result["params_hash"],
                                                 "passed": passed, "net_pnl": result["summary"]["net_pnl"],
                                                 "from": result["first_day"], "to": result["last_day"]})
    keys = ("symbols", "first_day", "last_day", "summary", "metrics", "split", "by_symbol", "config", "validation",
            "monte_carlo", "params_hash")
    out = {"id": row.id, **{k: result[k] for k in keys}}
    if result.get("walk_forward"):
        out["walk_forward"] = {k: v for k, v in result["walk_forward"].items() if k != "out_of_sample_daily"}
    return out


@router.get("/backtest/{user_id}")
async def list_backtests(user_id: str, user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    rows = (await session.execute(select(Backtest).where(Backtest.user_id == user.id)
                                  .order_by(Backtest.created_at.desc()).limit(50))).scalars().all()
    out = []
    for r in rows:
        res = json.loads(r.result_json)
        out.append({"id": r.id, "created_at": r.created_at.isoformat(), "symbols": res["symbols"],
                    "first_day": res["first_day"], "last_day": res["last_day"], "summary": res["summary"],
                    "passed": bool(r.passed), "params_hash": r.params_hash})
    return {"backtests": out}


@router.get("/backtest/{user_id}/{backtest_id}")
async def get_backtest(user_id: str, backtest_id: str, user: User = Depends(current_user),
                       session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    row = await session.get(Backtest, backtest_id)
    if not row or row.user_id != user.id:
        raise HTTPException(404, "Not found")
    return {"id": row.id, "created_at": row.created_at.isoformat(), **json.loads(row.result_json)}


@router.get("/journal/{user_id}")
async def get_journal(user_id: str, days: int = Query(30, ge=1, le=365), mode: str = Query("paper", pattern="^(paper|live|all)$"),
                      user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    from app.api.users import load_agent_config
    try:
        capital = float((await load_agent_config(session, user.id)).get("capital", 25000.0))
    except ValueError:
        capital = 25000.0
    data = await journal.journal(user.id, days, None if mode == "all" else mode, capital)
    latest = (await session.execute(select(Backtest).where(Backtest.user_id == user.id)
                                     .order_by(Backtest.created_at.desc()).limit(1))).scalar_one_or_none()
    if latest:
        res = json.loads(latest.result_json)
        data["latest_backtest"] = {"id": latest.id, "symbols": res["symbols"], "first_day": res["first_day"],
                                   "last_day": res["last_day"], "summary": res["summary"]}
    return data
