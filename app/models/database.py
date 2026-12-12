import logging
import uuid
from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String, Text, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import declarative_base

from app.config import get_settings

logger = logging.getLogger("tradeagent.db")
Base = declarative_base()

_engine = None
_sessionmaker = None


def utcnow() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


def new_id() -> str:
    return str(uuid.uuid4())


class User(Base):
    __tablename__ = "users"
    id              = Column(String, primary_key=True, default=new_id)
    email           = Column(String, unique=True, nullable=False)
    name            = Column(String)
    hashed_password = Column(String)
    plan            = Column(String, default="free")
    stripe_customer = Column(String)
    created_at      = Column(DateTime, default=utcnow)
    is_active       = Column(Boolean, default=True)


class UserKeys(Base):
    """Broker/AI keys, each encrypted with ENCRYPTION_KEY, plus the non-secret trading settings."""
    __tablename__ = "user_keys"
    user_id              = Column(String, primary_key=True)
    anthropic_key_enc    = Column(Text)
    kite_key_enc         = Column(Text)
    kite_secret_enc      = Column(Text)
    kite_token_enc       = Column(Text)
    news_key_enc         = Column(Text)
    alert_secrets_enc    = Column(Text)
    trade_config_json    = Column(Text)
    updated_at           = Column(DateTime, default=utcnow)


class Signal(Base):
    __tablename__ = "signals"
    id          = Column(String, primary_key=True, default=new_id)
    user_id     = Column(String, nullable=False, index=True)
    symbol      = Column(String)
    action      = Column(String)
    entry       = Column(Float)
    target      = Column(Float)
    sl          = Column(Float)
    qty         = Column(Integer)
    confidence  = Column(Integer)
    reasoning   = Column(Text)
    # pending (waiting for approval) / rejected / expired / executed / skipped
    status      = Column(String, default="new")
    status_note = Column(Text)
    executed    = Column(Boolean, default=False)
    created_at  = Column(DateTime, default=utcnow)


class Trade(Base):
    __tablename__ = "trades"
    id           = Column(String, primary_key=True, default=new_id)
    user_id      = Column(String, nullable=False, index=True)
    signal_id    = Column(String)
    mode         = Column(String)       # paper / live
    symbol       = Column(String)
    side         = Column(String)       # BUY / SELL (the entry side)
    qty          = Column(Integer)
    entry_price  = Column(Float)
    sl           = Column(Float)
    target       = Column(Float)
    exit_price   = Column(Float)
    exit_reason  = Column(String)       # target / stoploss / squareoff / manual
    pnl          = Column(Float)        # gross, before charges
    charges      = Column(Float)        # estimated Zerodha charges for the round trip
    entry_order_id = Column(String)
    sl_order_id    = Column(String)
    # entry_placed / open / closed / cancelled
    status       = Column(String, default="entry_placed")
    opened_at    = Column(DateTime, default=utcnow)
    closed_at    = Column(DateTime)


class Backtest(Base):
    __tablename__ = "backtests"
    id          = Column(String, primary_key=True, default=new_id)
    user_id     = Column(String, nullable=False, index=True)
    request_json = Column(Text)
    result_json  = Column(Text)
    params_hash = Column(String, index=True)     # strategy parameters + symbols that were tested
    passed      = Column(Boolean, default=False) # the validation gate
    created_at  = Column(DateTime, default=utcnow)


class RiskState(Base):
    """Kill switch / halt, persisted so a restart does not quietly resume trading."""
    __tablename__ = "risk_state"
    user_id     = Column(String, primary_key=True)
    halted      = Column(Boolean, default=False)
    reason      = Column(Text)
    updated_at  = Column(DateTime, default=utcnow)


class AuditEvent(Base):
    """Append-only, hash-chained (see app/trading/audit.py). Never updated or deleted by the app."""
    __tablename__ = "audit_events"
    seq          = Column(Integer, primary_key=True, autoincrement=True)
    user_id      = Column(String, nullable=False, index=True)
    kind         = Column(String, nullable=False)
    payload_json = Column(Text, nullable=False)
    prev_hash    = Column(String, nullable=False)
    hash         = Column(String, nullable=False)
    created_at   = Column(DateTime, nullable=False)


def _ensure_engine():
    global _engine, _sessionmaker
    if _engine is None:
        _engine = create_async_engine(get_settings().database_url, echo=False)
        _sessionmaker = async_sessionmaker(_engine, class_=AsyncSession, expire_on_commit=False)
    return _engine


def session_factory() -> async_sessionmaker:
    _ensure_engine()
    return _sessionmaker


async def get_session():
    """FastAPI dependency."""
    async with session_factory()() as session:
        yield session


async def init_db():
    engine = _ensure_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        # Older databases: add the columns this version introduced (SQLite has no IF NOT EXISTS here).
        await conn.run_sync(_add_missing_columns)
    logger.info("Database ready")


def _add_missing_columns(sync_conn):
    from sqlalchemy import inspect, text
    insp = inspect(sync_conn)
    for table in Base.metadata.sorted_tables:
        if not insp.has_table(table.name):
            continue
        have = {c["name"] for c in insp.get_columns(table.name)}
        for col in table.columns:
            if col.name not in have:
                sync_conn.execute(text(f'ALTER TABLE {table.name} ADD COLUMN {col.name} {col.type.compile(sync_conn.dialect)}'))


async def reset_engine_for_tests():
    global _engine, _sessionmaker
    if _engine is not None:
        await _engine.dispose()
    _engine = None
    _sessionmaker = None


async def count_users(session: AsyncSession) -> int:
    from sqlalchemy import func
    return (await session.execute(select(func.count()).select_from(User))).scalar_one()
