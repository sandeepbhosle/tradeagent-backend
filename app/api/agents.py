import logging

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.models.database import User
from app.security import current_user, same_user
from app.state import agent_manager

logger = logging.getLogger("tradeagent.agents")
router = APIRouter()


class AgentStartRequest(BaseModel):
    # Kept for the dashboard's request shape. The agent uses the saved settings
    # (watchlist, mode); change those with POST /api/users/keys/{user_id}.
    symbol: str = ""
    timeframe: str = "5min"
    mode: str = ""


class ApproveRequest(BaseModel):
    signal_id: str | None = None


@router.post("/start/{user_id}")
async def start_agent(user_id: str, req: AgentStartRequest | None = None, user: User = Depends(current_user)):
    same_user(user_id, user)
    try:
        worker = await agent_manager.start_agent(user.id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"status": "started", "user_id": user.id, "mode": worker.config["trade_mode"]}


@router.post("/stop/{user_id}")
async def stop_agent(user_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    await agent_manager.stop_agent(user.id)
    return {"status": "stopped", "user_id": user.id}


@router.post("/approve/{user_id}")
async def approve_signal(user_id: str, req: ApproveRequest | None = None, user: User = Depends(current_user)):
    same_user(user_id, user)
    ok, message = await agent_manager.approve(user.id, req.signal_id if req else None)
    if not ok:
        raise HTTPException(status_code=409, detail=message)
    return {"status": "approved", "user_id": user.id, "message": message}


@router.post("/reject/{user_id}")
async def reject_signal(user_id: str, req: ApproveRequest, user: User = Depends(current_user)):
    same_user(user_id, user)
    if not req.signal_id or not await agent_manager.reject(user.id, req.signal_id):
        raise HTTPException(status_code=404, detail="That signal is not waiting for approval")
    return {"status": "rejected"}


@router.get("/status/{user_id}")
async def agent_status(user_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    return agent_manager.status(user.id)
