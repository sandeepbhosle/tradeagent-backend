"""
Login tokens and the checks every route uses.

Routes keep their old paths (/api/.../{user_id}) so the dashboard's URLs still work,
but the user_id in the path must now match the signed-in user, otherwise 403.
"""

import base64
import hashlib
from datetime import datetime, timedelta, timezone

import bcrypt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.models.database import User, get_session

ALGORITHM = "HS256"
bearer = HTTPBearer(auto_error=False)


def _prehash(password: str) -> bytes:
    # bcrypt reads at most 72 bytes; a SHA-256 digest first lets long passwords count in full.
    return base64.b64encode(hashlib.sha256(password.encode()).digest())


def hash_password(password: str) -> str:
    return bcrypt.hashpw(_prehash(password), bcrypt.gensalt()).decode()


def verify_password(password: str, hashed: str | None) -> bool:
    if not hashed:
        return False
    try:
        return bcrypt.checkpw(_prehash(password), hashed.encode())
    except ValueError:
        return False


def make_token(user: User) -> str:
    s = get_settings()
    exp = datetime.now(timezone.utc) + timedelta(hours=s.jwt_hours)
    return jwt.encode({"sub": user.id, "email": user.email, "exp": exp}, s.jwt_secret, algorithm=ALGORITHM)


def user_id_from_token(token: str | None) -> str | None:
    if not token:
        return None
    try:
        payload = jwt.decode(token, get_settings().jwt_secret, algorithms=[ALGORITHM])
    except JWTError:
        return None
    sub = payload.get("sub")
    return sub if isinstance(sub, str) and sub else None


async def current_user(
    creds: HTTPAuthorizationCredentials | None = Depends(bearer),
    session: AsyncSession = Depends(get_session),
) -> User:
    uid = user_id_from_token(creds.credentials if creds else None)
    if not uid:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Sign in again", headers={"WWW-Authenticate": "Bearer"})
    user = await session.get(User, uid)
    if not user or not user.is_active:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Sign in again", headers={"WWW-Authenticate": "Bearer"})
    return user


def same_user(user_id: str, user: User) -> None:
    """The path's user_id must be the signed-in user."""
    if user_id != user.id:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Not your account")
