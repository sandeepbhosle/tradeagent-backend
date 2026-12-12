"""Journal and backtest routes."""

import asyncio
from datetime import date, datetime, timezone

import pytest
from fastapi.testclient import TestClient

from synthetic import random_walk


@pytest.fixture
def client(fresh_db):
    from app.main import app
    with TestClient(app) as c:
        yield c


def login(c):
    r = c.post("/api/auth/register", json={"email": "me@example.com", "password": "a long password"}).json()
    return r["user_id"], {"Authorization": f"Bearer {r['token']}"}


def add_trades(user_id, rows):
    from app.models.database import Trade, session_factory

    async def go():
        async with session_factory()() as s:
            for r in rows:
                s.add(Trade(user_id=user_id, status="closed", mode=r.get("mode", "paper"), symbol="X", side="BUY", qty=10,
                            entry_price=100, exit_price=100, pnl=r["pnl"], charges=r["charges"], exit_reason=r["reason"],
                            closed_at=r["closed_at"]))
            await s.commit()
    asyncio.run(go())


def test_journal_groups_by_india_day_and_takes_off_charges(client):
    uid, h = login(client)
    add_trades(uid, [
        # 13 Dec 2026 04:00 UTC = 09:30 IST, and 20:00 UTC = 01:30 IST on 14 Dec.
        {"pnl": 300, "charges": 20, "reason": "target", "closed_at": datetime(2026, 12, 11, 6, 0)},
        {"pnl": -100, "charges": 20, "reason": "stoploss", "closed_at": datetime(2026, 12, 11, 8, 0)},
        {"pnl": -200, "charges": 20, "reason": "stoploss", "closed_at": datetime(2026, 12, 14, 5, 0)},
        {"pnl": 999, "charges": 0, "reason": "target", "closed_at": datetime(2026, 12, 14, 5, 0), "mode": "live"},
    ])
    from app.trading import journal

    data = asyncio.run(journal.journal(uid, days=10, mode="paper", today=date(2026, 12, 14)))
    assert [d["day"] for d in data["daily"]] == ["2026-12-11", "2026-12-14"]
    assert data["daily"][0]["net_pnl"] == 160 and data["daily"][1]["cumulative"] == -60
    assert data["daily"][1]["drawdown"] == 220
    assert data["summary"]["trades"] == 3 and data["summary"]["charges"] == 60

    r = client.get(f"/api/journal/{uid}?days=365&mode=all", headers=h)
    assert r.status_code == 200 and r.json()["summary"]["trades"] == 4


def test_journal_needs_login_and_own_account(client):
    uid, h = login(client)
    assert client.get(f"/api/journal/{uid}").status_code == 401
    assert client.get("/api/journal/other", headers=h).status_code == 403


def test_backtest_route_runs_saves_and_lists(client, monkeypatch):
    uid, h = login(client)
    client.post(f"/api/users/keys/{uid}", headers=h, json={"kite_api_key": "a", "kite_access_token": "b",
                                                           "watchlist": ["AAA", "BBB"], "capital": 50000})
    from app.trading import history

    async def fake_kite(kite, symbols, start, end, cache_dir, today=None):
        return {s: random_walk(days=25, seed=i) for i, s in enumerate(symbols)}
    monkeypatch.setattr(history, "from_kite", fake_kite)

    r = client.post(f"/api/backtest/{uid}", headers=h, json={"start": "2026-06-01", "end": "2026-07-15"})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["symbols"] == ["AAA", "BBB"] and body["config"]["capital"] == 50000
    assert "trades" not in body                         # the list stays out of the quick reply

    listed = client.get(f"/api/backtest/{uid}", headers=h).json()["backtests"]
    assert len(listed) == 1 and listed[0]["id"] == body["id"]
    full = client.get(f"/api/backtest/{uid}/{body['id']}", headers=h).json()
    assert "trades" in full
    assert client.get(f"/api/journal/{uid}", headers=h).json()["latest_backtest"]["id"] == body["id"]


def test_backtest_route_checks_its_input(client):
    uid, h = login(client)
    assert client.post(f"/api/backtest/{uid}", headers=h, json={"start": "2026-06-01", "end": "2026-05-01"}).status_code == 400
    assert client.post(f"/api/backtest/{uid}", headers=h, json={"start": "2025-01-01", "end": "2026-06-01"}).status_code == 400
    r = client.post(f"/api/backtest/{uid}", headers=h, json={"start": "2026-06-01", "end": "2026-07-01", "symbols": ["X"]})
    assert r.status_code == 400 and "Kite" in r.json()["detail"]
