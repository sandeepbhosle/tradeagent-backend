import logging

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.models.database import User, count_users, get_session
from app.security import current_user, hash_password, make_token, verify_password

logger = logging.getLogger("tradeagent.auth")
router = APIRouter()


class RegisterRequest(BaseModel):
    email: str = Field(min_length=3, max_length=200)
    password: str = Field(min_length=10, max_length=200)
    name: str = Field(default="", max_length=100)
    plan: str = "free"   # kept for the dashboard's request shape; ignored


class LoginRequest(BaseModel):
    email: str
    password: str


def _reply(user: User) -> dict:
    return {"token": make_token(user), "plan": user.plan, "user_id": user.id, "name": user.name}


@router.post("/register")
async def register(req: RegisterRequest, session: AsyncSession = Depends(get_session)):
    email = req.email.strip().lower()
    # One account per server: the owner signs up once, then sign-up closes (unless ALLOW_SIGNUP=1).
    if await count_users(session) and not get_settings().allow_signup:
        raise HTTPException(status_code=403, detail="Sign-up is closed on this server")
    if (await session.execute(select(User).where(User.email == email))).scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(email=email, name=req.name.strip(), hashed_password=hash_password(req.password), plan="owner")
    session.add(user)
    await session.commit()
    logger.info("Account created")
    return _reply(user)


@router.post("/login")
async def login(req: LoginRequest, session: AsyncSession = Depends(get_session)):
    user = (await session.execute(select(User).where(User.email == req.email.strip().lower()))).scalar_one_or_none()
    from app.trading import audit
    if not user or not user.is_active or not verify_password(req.password, user.hashed_password):
        if user:
            await audit.append(user.id, "login_failed", {})
        raise HTTPException(status_code=401, detail="Invalid email or password")
    await audit.append(user.id, "login", {})
    return _reply(user)


@router.get("/me")
async def me(user: User = Depends(current_user)):
    return {"user_id": user.id, "email": user.email, "name": user.name, "plan": user.plan}
