import logging

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.database import Signal, Trade, User, get_session
from app.security import current_user, same_user

logger = logging.getLogger("tradeagent.signals")
router = APIRouter()


def _row(obj) -> dict:
    out = {}
    for c in obj.__table__.columns:
        v = getattr(obj, c.name)
        out[c.name] = v.isoformat() if hasattr(v, "isoformat") else v
    return out


@router.get("/history/{user_id}")
async def signal_history(user_id: str, limit: int = Query(50, ge=1, le=500),
                         user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    rows = (await session.execute(select(Signal).where(Signal.user_id == user.id)
                                  .order_by(Signal.created_at.desc()).limit(limit))).scalars().all()
    total = (await session.execute(select(func.count()).select_from(Signal).where(Signal.user_id == user.id))).scalar_one()
    return {"signals": [_row(r) for r in rows], "total": total}


@router.get("/trades/{user_id}")
async def trade_history(user_id: str, limit: int = Query(50, ge=1, le=500),
                        user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    rows = (await session.execute(select(Trade).where(Trade.user_id == user.id)
                                  .order_by(Trade.opened_at.desc()).limit(limit))).scalars().all()
    total = (await session.execute(select(func.count()).select_from(Trade).where(Trade.user_id == user.id))).scalar_one()
    return {"trades": [_row(r) for r in rows], "total": total}
