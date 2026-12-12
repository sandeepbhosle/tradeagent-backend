"""Stage A: the US ETF portfolio through Interactive Brokers, and the LRS remittance ledger."""

import asyncio
import json
import re
import logging
from datetime import date, datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import Backtest, Remittance, UsNav, UsOrder, UsPlan, User, get_session
from app.security import current_user, same_user
from app.state import us_service
from app.trading import audit
from app.us import backtest as us_backtest
from app.us import guard, nyse
from app.us.ibkr import IBKRClient, IBKRError, read_csv
from app.us.runner import UsRunner, clean_settings, load_settings, plan_dict, save_settings
from app.us.strategy import PortfolioParams, param_errors
from app.us.universe import CASH, universe_from

logger = logging.getLogger("tradeagent.us.api")
router = APIRouter()

LRS_LIMIT_USD = 250_000


class UsSettingsIn(BaseModel):
    us_enabled: bool = False
    mode: str = Field("paper", pattern="^(paper|live)$")
    approval: str = Field("always", pattern="^(always|auto)$")
    live_auto_confirmed: bool = False
    confirm_live: bool = False                    # must be true to switch to live
    ibkr_host: str = Field("127.0.0.1", max_length=100)
    ibkr_port: int = Field(4002, ge=1, le=65535)
    ibkr_client_id: int = Field(17, ge=0, le=999)
    ibkr_account: str = Field("", max_length=20)
    symbols: list[str] = Field(default_factory=list, max_length=25)
    params: dict = Field(default_factory=dict)
    park_cash: bool = True
    cash_buffer_pct: float = Field(1.0, ge=0, le=10)


def _private_host(host: str) -> bool:
    import ipaddress
    if host == "localhost":
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False
    return ip.is_loopback or ip.is_private


@router.get("/settings/{user_id}")
async def get_settings_(user_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    return {"settings": await load_settings(user.id), "running": us_service.running(user.id)}


@router.post("/settings/{user_id}")
async def set_settings(user_id: str, body: UsSettingsIn, user: User = Depends(current_user)):
    same_user(user_id, user)
    if not _private_host(body.ibkr_host):
        raise HTTPException(400, "IB Gateway must run on this machine or your private network")
    bad = [x for x in body.symbols if not re.fullmatch(r"[A-Za-z][A-Za-z.]{0,7}", x.strip())]
    if bad:
        raise HTTPException(400, f"Not a US ticker: {', '.join(bad[:5])}")
    problems = param_errors(body.params)
    if problems:
        raise HTTPException(400, "; ".join(problems))
    old = await load_settings(user.id)
    if body.mode == "live" and old["mode"] != "live" and not body.confirm_live:
        raise HTTPException(400, "Switching to live trading needs confirm_live: true")
    saved = await save_settings(user.id, body.model_dump(exclude={"confirm_live"}))
    await audit.append(user.id, "us_settings_saved", {k: v for k, v in saved.items() if k != "params"} | {"params": saved["params"]})
    if saved["us_enabled"]:
        us_service.start(user.id)
    else:
        await us_service.stop(user.id)
    return {"settings": saved, "running": us_service.running(user.id)}


@router.post("/test/{user_id}")
async def test_connection(user_id: str, user: User = Depends(current_user)):
    """Connects to IB Gateway and reads the account (read only; places nothing)."""
    same_user(user_id, user)
    s = await load_settings(user.id)
    c = IBKRClient(s["ibkr_host"], s["ibkr_port"], s["ibkr_client_id"] + 1, s["ibkr_account"])
    try:
        account = await c.connect()
        values = await c.account_values()
        positions = c.positions()
    except IBKRError as e:
        return {"ok": False, "error": str(e)}
    finally:
        await c.disconnect()
    problem = guard.check_account(s["mode"], account)
    return {"ok": problem is None, "account": account, "mode": s["mode"], "problem": problem,
            "nav": values["nav"], "cash": values["cash"], "account_type": values["account_type"], "positions": positions}


def _next_times() -> dict:
    now = nyse.now_ny()
    d = now.date()
    if not nyse.is_trading_day(d) or now.time() >= nyse.close_time(d):
        d = nyse.next_trading_day(d)
    close = datetime.combine(d, nyse.close_time(d), tzinfo=nyse.NY)
    from zoneinfo import ZoneInfo
    ist = ZoneInfo("Asia/Kolkata")
    return {"next_session": d.isoformat(), "orders_go_in_ny": (close - timedelta(minutes=20)).isoformat(),
            "orders_go_in_india": (close - timedelta(minutes=20)).astimezone(ist).isoformat(),
            "next_plan_india": (close + timedelta(minutes=20)).astimezone(ist).isoformat()}


def _last_finished_session(minutes_after: int = 0) -> date:
    now = nyse.now_ny()
    d = now.date()
    close = nyse.close_time(d)
    if close and now >= datetime.combine(d, close, tzinfo=nyse.NY) + timedelta(minutes=minutes_after):
        return d
    return nyse.previous_trading_day(d)


@router.get("/status/{user_id}")
async def status(user_id: str, user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    s = await load_settings(user.id)
    await UsRunner(user.id, s).expire_stale()
    plan = (await session.execute(select(UsPlan).where(UsPlan.user_id == user.id).order_by(UsPlan.created_at.desc())
                                  .limit(1))).scalar_one_or_none()
    nav = (await session.execute(select(UsNav).where(UsNav.user_id == user.id).order_by(UsNav.date.desc())
                                 .limit(1))).scalar_one_or_none()
    return {"enabled": s["us_enabled"], "running": us_service.running(user.id), "mode": s["mode"],
            "approval": s["approval"], "symbols": s["symbols"], "times": _next_times(),
            "plan": plan_dict(plan) if plan else None,
            "nav": {"date": nav.date, "nav": nav.nav, "cash": nav.cash, "account": nav.account,
                    "positions": json.loads(nav.positions_json or "{}")} if nav else None}


@router.get("/plans/{user_id}")
async def plans(user_id: str, limit: int = Query(30, ge=1, le=300), user: User = Depends(current_user),
                session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    await UsRunner(user.id, await load_settings(user.id)).expire_stale()
    rows = (await session.execute(select(UsPlan).where(UsPlan.user_id == user.id).order_by(UsPlan.created_at.desc())
                                  .limit(limit))).scalars().all()
    return [plan_dict(p) for p in rows]


@router.post("/plans/{user_id}/{plan_id}/approve")
async def approve(user_id: str, plan_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    ok, msg = await UsRunner(user.id, await load_settings(user.id)).approve(plan_id)
    if not ok:
        raise HTTPException(409, msg)
    return {"ok": True, "message": msg}


@router.post("/plans/{user_id}/{plan_id}/reject")
async def reject(user_id: str, plan_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    if not await UsRunner(user.id, await load_settings(user.id)).reject(plan_id):
        raise HTTPException(409, "Only a plan that is waiting or approved (not yet placed) can be rejected")
    return {"ok": True}


@router.post("/plan-now/{user_id}")
async def plan_now(user_id: str, user: User = Depends(current_user)):
    """Makes the plan from the last finished close now (if the scheduled run was missed)."""
    same_user(user_id, user)
    d = _last_finished_session(minutes_after=15)
    return await UsRunner(user.id, await load_settings(user.id)).after_close(d)


@router.get("/orders/{user_id}")
async def orders(user_id: str, limit: int = Query(100, ge=1, le=1000), user: User = Depends(current_user),
                 session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    rows = (await session.execute(select(UsOrder).where(UsOrder.user_id == user.id).order_by(UsOrder.placed_at.desc())
                                  .limit(limit))).scalars().all()
    return [{"plan_id": r.plan_id, "symbol": r.symbol, "side": r.side, "qty": r.qty, "status": r.status,
             "filled": r.filled, "avg_price": r.avg_price, "commission": r.commission,
             "placed_at": r.placed_at.isoformat() if r.placed_at else None} for r in rows]


@router.get("/nav/{user_id}")
async def nav_history(user_id: str, user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    rows = (await session.execute(select(UsNav).where(UsNav.user_id == user.id).order_by(UsNav.date))).scalars().all()
    return [{"date": r.date, "mode": r.mode, "nav": r.nav, "cash": r.cash} for r in rows]


# ---- backtest --------------------------------------------------------------------------------

class UsBacktestIn(BaseModel):
    source: str = Field("ibkr", pattern="^(ibkr|cache)$")   # cache: the CSVs saved from earlier IBKR downloads
    symbols: list[str] = Field(default_factory=list, max_length=25)
    params: dict = Field(default_factory=dict)
    capital: float = Field(25000, ge=1000, le=10_000_000)
    slippage_pct: float = Field(0.03, ge=0, le=1)
    walk_forward: bool = True
    thresholds: dict = Field(default_factory=dict)


@router.post("/backtest/{user_id}")
async def run_backtest(user_id: str, req: UsBacktestIn, user: User = Depends(current_user),
                       session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    problems = param_errors(req.params)
    if problems:
        raise HTTPException(400, "; ".join(problems))
    s = await load_settings(user.id)
    assets = universe_from(req.symbols or s["symbols"])
    params = PortfolioParams.from_dict(req.params or s["params"])
    symbols = [a.symbol for a in assets] + [CASH.symbol]
    through = _last_finished_session()
    bars = {}
    if req.source == "ibkr":
        c = IBKRClient(s["ibkr_host"], s["ibkr_port"], s["ibkr_client_id"] + 2, s["ibkr_account"])
        try:
            await c.connect()
            for sym in symbols:
                try:
                    bars[sym] = await c.daily_bars(sym, through=through)
                except IBKRError:
                    bars[sym] = []
        except IBKRError as e:
            raise HTTPException(503, str(e))
        finally:
            await c.disconnect()
    else:
        for sym in symbols:
            bars[sym] = read_csv(IBKRClient().cache_dir / f"{sym}.csv")
    missing = [a.symbol for a in assets if not bars.get(a.symbol)]
    if len(missing) == len(assets):
        raise HTTPException(400, "No price history for any of the symbols")
    cfg = us_backtest.PortfolioConfig(capital=req.capital, slippage_pct=req.slippage_pct, params=params)
    from app.api.research import _process_pool
    loop = asyncio.get_running_loop()
    result = await loop.run_in_executor(_process_pool(), us_backtest.full_report, bars, assets, cfg, req.thresholds,
                                        req.walk_forward)
    result["missing_symbols"] = missing
    result["data_source"] = "IBKR adjusted daily closes" if req.source == "ibkr" else "saved IBKR closes"
    row = Backtest(user_id=user.id, request_json=json.dumps({"market": "US", **req.model_dump()}),
                   result_json=json.dumps(result), params_hash=result["params_hash"],
                   passed=bool(result["validation"]["passed"]))
    session.add(row)
    await session.commit()
    await audit.append(user.id, "us_backtest", {"id": row.id, "params_hash": row.params_hash, "passed": row.passed,
                                                "summary": result["summary"]})
    return {"id": row.id, **result}


# ---- remittances (LRS) -----------------------------------------------------------------------

def financial_year(d: date) -> str:
    start = d.year if d.month >= 4 else d.year - 1
    return f"{start}-{str(start + 1)[-2:]}"


class RemittanceIn(BaseModel):
    date: date
    amount_usd: float = Field(gt=0, le=1_000_000)
    amount_inr: float = Field(0, ge=0)
    bank: str = Field("", max_length=80)
    note: str = Field("", max_length=300)


async def _ledger(session, user_id) -> dict:
    rows = (await session.execute(select(Remittance).where(Remittance.user_id == user_id)
                                  .order_by(Remittance.date))).scalars().all()
    years = {}
    for r in rows:
        y = years.setdefault(r.fy, {"fy": r.fy, "usd": 0.0, "inr": 0.0, "count": 0})
        y["usd"] += r.amount_usd or 0
        y["inr"] += r.amount_inr or 0
        y["count"] += 1
    for y in years.values():
        y["limit_usd"] = LRS_LIMIT_USD
        y["left_usd"] = round(LRS_LIMIT_USD - y["usd"], 2)
        y["used_pct"] = round(100 * y["usd"] / LRS_LIMIT_USD, 1)
    return {"entries": [{"id": r.id, "date": r.date, "fy": r.fy, "amount_usd": r.amount_usd, "amount_inr": r.amount_inr,
                         "bank": r.bank, "note": r.note} for r in rows],
            "years": sorted(years.values(), key=lambda y: y["fy"]),
            "current_fy": financial_year(date.today()),
            "note": "LRS allows up to USD 250,000 per person per financial year (April-March), counted across all "
                    "your banks. TCS is collected by the bank on remittances above the yearly threshold; check the "
                    "current rate and how to claim it back with your bank or tax adviser."}


@router.get("/remittances/{user_id}")
async def remittances(user_id: str, user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    return await _ledger(session, user.id)


@router.post("/remittances/{user_id}")
async def add_remittance(user_id: str, body: RemittanceIn, user: User = Depends(current_user),
                         session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    if body.date > date.today():
        raise HTTPException(400, "The date is in the future")
    fy = financial_year(body.date)
    ledger = await _ledger(session, user.id)
    used = next((y["usd"] for y in ledger["years"] if y["fy"] == fy), 0.0)
    warning = None
    if used + body.amount_usd > LRS_LIMIT_USD:
        warning = f"This takes FY {fy} to ${used + body.amount_usd:,.0f}, over the ${LRS_LIMIT_USD:,} LRS limit."
    row = Remittance(user_id=user.id, date=body.date.isoformat(), amount_usd=body.amount_usd, amount_inr=body.amount_inr,
                     fy=fy, bank=body.bank, note=body.note)
    session.add(row)
    await session.commit()
    await audit.append(user.id, "remittance_added", {"id": row.id, "date": row.date, "usd": row.amount_usd, "fy": fy})
    return {"id": row.id, "warning": warning, **(await _ledger(session, user.id))}


@router.post("/remittances/{user_id}/{entry_id}/delete")
async def delete_remittance(user_id: str, entry_id: str, user: User = Depends(current_user),
                            session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    row = await session.get(Remittance, entry_id)
    if not row or row.user_id != user.id:
        raise HTTPException(404, "Not found")
    await session.delete(row)
    await session.commit()
    await audit.append(user.id, "remittance_deleted", {"id": entry_id, "date": row.date, "usd": row.amount_usd})
    return await _ledger(session, user.id)
