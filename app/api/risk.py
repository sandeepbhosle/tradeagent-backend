"""Kill switch, risk state and the audit log."""

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel, Field

from app.models.database import User
from app.security import current_user, same_user
from app.state import agent_manager
from app.trading import audit

router = APIRouter()


class KillRequest(BaseModel):
    reason: str = Field("Kill switch pressed", max_length=300)
    flatten: bool = False      # also close the agent's open positions now


@router.post("/risk/kill/{user_id}")
async def kill(user_id: str, req: KillRequest | None = None, user: User = Depends(current_user)):
    """Stops new orders at once, and keeps them stopped across restarts until resume."""
    same_user(user_id, user)
    req = req or KillRequest()
    return await agent_manager.kill(user.id, req.reason, req.flatten)


@router.post("/risk/resume/{user_id}")
async def resume(user_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    return await agent_manager.resume(user.id)


@router.get("/risk/{user_id}")
async def risk_state(user_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    return await agent_manager.risk_status(user.id)


@router.get("/audit/{user_id}")
async def audit_log(user_id: str, limit: int = Query(200, ge=1, le=2000), verify: bool = False,
                    user: User = Depends(current_user)):
    same_user(user_id, user)
    out = {"events": await audit.events(user.id, limit)}
    if verify:
        out["chain"] = await audit.verify(user.id)
    return out
