"""Kill switch and audit routes; backtest route saves the validation verdict."""

import asyncio
import sqlite3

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


def db_path():
    from app.config import get_settings
    return get_settings().database_url.split("///", 1)[1]


def test_kill_switch_persists_until_resume(client):
    uid, h = login(client)
    assert client.post(f"/api/risk/kill/{uid}", headers=h, json={"reason": "test"}).json()["halted"] is True
    from app.main import app
    with TestClient(app) as c2:                       # "restart"
        assert c2.get(f"/api/risk/{uid}", headers=h).json()["halted"] is True
        assert c2.post(f"/api/risk/resume/{uid}", headers=h).json()["halted"] is False
        assert c2.get(f"/api/risk/{uid}", headers=h).json()["halted"] is False


def test_kill_switch_needs_login(client):
    uid, h = login(client)
    assert client.post(f"/api/risk/kill/{uid}").status_code == 401
    assert client.post("/api/risk/kill/other", headers=h).status_code == 403


def test_audit_chain_verifies_and_detects_tampering(client):
    uid, h = login(client)
    client.post("/api/auth/login", json={"email": "me@example.com", "password": "a long password"})
    client.post(f"/api/users/keys/{uid}", headers=h, json={"anthropic_key": "sk-SECRET", "watchlist": ["TCS"]})
    client.post(f"/api/risk/kill/{uid}", headers=h, json={"reason": "x"})
    r = client.get(f"/api/audit/{uid}?verify=true", headers=h).json()
    assert r["chain"] == {"ok": True, "events": 3}
    kinds = [e["kind"] for e in r["events"]]
    assert kinds == ["kill_switch", "settings_saved", "login"]
    assert "SECRET" not in str(r) and "anthropic_key" in str(r)     # which key changed, never its value

    con = sqlite3.connect(db_path())
    con.execute("update audit_events set payload_json = '{\"reason\": \"edited\"}' where kind = 'kill_switch'")
    con.commit()
    chain = client.get(f"/api/audit/{uid}?verify=true", headers=h).json()["chain"]
    assert chain["ok"] is False and chain["broken_at_seq"] == 3


def test_backtest_route_saves_the_validation_verdict(client, monkeypatch):
    uid, h = login(client)
    client.post(f"/api/users/keys/{uid}", headers=h, json={"kite_api_key": "a", "kite_access_token": "b",
                                                           "watchlist": ["AAA"]})
    from app.trading import history

    async def fake_kite(kite, symbols, start, end, cache_dir, today=None):
        return {s: random_walk(days=45, seed=9) for s in symbols}
    monkeypatch.setattr(history, "from_kite", fake_kite)
    r = client.post(f"/api/backtest/{uid}", headers=h,
                    json={"start": "2026-06-01", "end": "2026-08-01", "train_days": 20, "test_days": 10})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["validation"]["passed"] is False and body["params_hash"]
    assert {"sharpe", "sortino", "cagr_pct", "cost_per_trade"} <= set(body["metrics"])
    assert body["walk_forward"]["folds"]
    listed = client.get(f"/api/backtest/{uid}", headers=h).json()["backtests"][0]
    assert listed["passed"] is False and listed["params_hash"] == body["params_hash"]
    assert any(e["kind"] == "backtest" for e in client.get(f"/api/audit/{uid}", headers=h).json()["events"])


def test_settings_accept_the_new_modes_and_limits(client):
    uid, h = login(client)
    r = client.post(f"/api/users/keys/{uid}", headers=h, json={"approval_mode": "semi", "semi_auto_max_order_value": 5000,
                                                               "max_portfolio_drawdown_pct": 8})
    assert r.status_code == 200
    s = client.get(f"/api/users/keys/{uid}", headers=h).json()["settings"]
    assert s["approval_mode"] == "semi" and s["max_portfolio_drawdown_pct"] == 8
    assert client.post(f"/api/users/keys/{uid}", headers=h, json={"approval_mode": "yolo"}).status_code == 422
