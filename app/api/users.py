import json
import logging
from typing import Literal

from cryptography.fernet import InvalidToken
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.models.database import User, UserKeys, get_session, utcnow
from app.security import current_user, same_user
from app.trading import decision

logger = logging.getLogger("tradeagent.users")
router = APIRouter()

# Request field -> encrypted column. An empty value means "keep what is saved".
SECRET_COLUMNS = {
    "anthropic_key": "anthropic_key_enc",
    "kite_api_key": "kite_key_enc",
    "kite_api_secret": "kite_secret_enc",
    "kite_access_token": "kite_token_enc",
    "news_api_key": "news_key_enc",
}
ALERT_SECRETS = ("telegram_bot_token", "twilio_sid", "twilio_token")


class KeyConfig(BaseModel):
    anthropic_key: str = ""
    kite_api_key: str = ""
    kite_api_secret: str = ""
    kite_access_token: str = ""
    news_api_key: str = ""
    telegram_bot_token: str = ""
    twilio_sid: str = ""
    twilio_token: str = ""

    trade_mode: Literal["paper", "live"] = "paper"
    approval_mode: Literal["always", "semi", "auto"] = "always"
    semi_auto_max_order_value: float = Field(10000, ge=0)
    live_auto_confirmed: bool = False
    max_portfolio_drawdown_pct: float = Field(10.0, gt=0, le=50)
    max_broker_errors: int = Field(3, ge=1, le=20)
    stale_feed_seconds: int = Field(60, ge=10, le=600)
    claude_model: str = decision.DEFAULT_MODEL
    claude_effort: Literal["low", "medium", "high", "xhigh", "max"] = decision.DEFAULT_EFFORT
    signal_source: Literal["rules", "ai"] = "rules"
    strategy: dict = Field(default_factory=dict)      # overrides for the rule's parameters
    watchlist: list[str] = Field(default_factory=list, max_length=10)
    capital: float = Field(25000, gt=0)
    risk_per_trade_pct: float = Field(1.0, gt=0, le=5)
    max_capital: float = Field(25000, gt=0)
    max_daily_loss: float = Field(2500, gt=0)
    max_positions: int = Field(2, ge=1, le=10)
    min_confidence: int = Field(70, ge=0, le=100)
    min_rr: float = Field(1.5, ge=1)
    squareoff_time: str = Field("15:10", pattern=r"^(09|1[0-5]):[0-5]\d$")
    last_entry_time: str = Field("15:00", pattern=r"^(09|1[0-5]):[0-5]\d$")
    analysis_interval_minutes: int = 5
    alert_channel: str = "telegram"
    telegram_chat_id: str = ""
    whatsapp_number: str = ""


SETTING_FIELDS = [f for f in KeyConfig.model_fields if f not in SECRET_COLUMNS and f not in ALERT_SECRETS]


@router.post("/keys/{user_id}")
async def save_keys(user_id: str, config: KeyConfig, user: User = Depends(current_user),
                    session: AsyncSession = Depends(get_session)):
    same_user(user_id, user)
    cipher = get_settings().cipher
    row = await session.get(UserKeys, user.id) or UserKeys(user_id=user.id)
    for field, column in SECRET_COLUMNS.items():
        value = getattr(config, field).strip()
        if value:
            setattr(row, column, cipher.encrypt(value.encode()).decode())
    try:
        alerts = json.loads(cipher.decrypt(row.alert_secrets_enc.encode())) if row.alert_secrets_enc else {}
    except InvalidToken:
        alerts = {}
    for f in ALERT_SECRETS:
        if getattr(config, f).strip():
            alerts[f] = getattr(config, f).strip()
    row.alert_secrets_enc = cipher.encrypt(json.dumps(alerts).encode()).decode()
    settings = config.model_dump(include=set(SETTING_FIELDS))
    settings["watchlist"] = [s.strip().upper() for s in settings["watchlist"] if s.strip()]
    row.trade_config_json = json.dumps(settings)
    row.updated_at = utcnow()
    session.add(row)
    await session.commit()
    from app.trading import audit
    await audit.append(user.id, "settings_saved", {
        "keys_updated": [f for f in list(SECRET_COLUMNS) + list(ALERT_SECRETS) if getattr(config, f).strip()],
        "settings": settings})
    return {"status": "keys_saved", "user_id": user.id}


@router.get("/keys/{user_id}")
async def get_keys_status(user_id: str, user: User = Depends(current_user), session: AsyncSession = Depends(get_session)):
    """Which keys are saved (never the keys themselves) and the trading settings."""
    same_user(user_id, user)
    row = await session.get(UserKeys, user.id)
    settings = json.loads(row.trade_config_json) if row and row.trade_config_json else {}
    return {
        **{f: bool(row and getattr(row, c)) for f, c in SECRET_COLUMNS.items()},
        "settings": settings,
        "trade_mode": settings.get("trade_mode", "paper"),
        "alert_channel": settings.get("alert_channel", "none"),
    }


async def load_agent_config(session: AsyncSession, user_id: str) -> dict:
    """Decrypted keys + settings for the agent. Empty dict if nothing is saved yet."""
    row = await session.get(UserKeys, user_id)
    if not row:
        return {}
    cipher = get_settings().cipher
    config = json.loads(row.trade_config_json) if row.trade_config_json else {}
    try:
        for field, column in SECRET_COLUMNS.items():
            enc = getattr(row, column)
            config[field] = cipher.decrypt(enc.encode()).decode() if enc else ""
        if row.alert_secrets_enc:
            config.update(json.loads(cipher.decrypt(row.alert_secrets_enc.encode())))
    except InvalidToken:
        raise ValueError("The saved keys cannot be read with this server's ENCRYPTION_KEY; save them again")
    return config


@router.get("/profile/{user_id}")
async def get_profile(user_id: str, user: User = Depends(current_user)):
    same_user(user_id, user)
    from app.state import agent_manager
    st = agent_manager.status(user.id)
    return {"user_id": user.id, "name": user.name, "plan": user.plan,
            "trades_today": st.get("trades_today", 0), "pnl_today": st.get("pnl_today", 0.0)}
