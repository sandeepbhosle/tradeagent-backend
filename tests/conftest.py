import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault("TRADEAGENT_DEV", "1")


@pytest.fixture
def fresh_db(tmp_path, monkeypatch):
    """A new SQLite file and fresh settings for each test."""
    import app.models.database as db
    from app.config import get_settings
    monkeypatch.setenv("DATABASE_URL", f"sqlite+aiosqlite:///{tmp_path / 'test.db'}")
    monkeypatch.setenv("TRADEAGENT_DEV", "1")
    monkeypatch.delenv("ALLOW_SIGNUP", raising=False)
    get_settings.cache_clear()
    db._engine = None
    db._sessionmaker = None
    yield
    get_settings.cache_clear()
    db._engine = None
    db._sessionmaker = None
