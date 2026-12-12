"""Login, ownership checks and saved keys through the real HTTP routes."""

import pytest
from fastapi.testclient import TestClient
from starlette.websockets import WebSocketDisconnect


@pytest.fixture
def client(fresh_db):
    from app.main import app
    with TestClient(app) as c:
        yield c


def register(c, email="owner@example.com", password="a long password"):
    r = c.post("/api/auth/register", json={"email": email, "password": password, "name": "Owner"})
    return r


def auth(token):
    return {"Authorization": f"Bearer {token}"}


def test_routes_need_a_login(client):
    # Before: every route answered anyone who knew or guessed a user id.
    for method, path in [("get", "/api/agents/status/u1"), ("post", "/api/agents/start/u1"),
                         ("post", "/api/agents/approve/u1"), ("get", "/api/signals/history/u1"),
                         ("get", "/api/users/keys/u1"), ("post", "/api/users/keys/u1")]:
        r = client.get(path) if method == "get" else client.post(path, json={})
        assert r.status_code == 401, (method, path, r.status_code)


def test_signup_is_closed_after_the_owner(client):
    assert register(client).status_code == 200
    r = register(client, email="someone@example.com")
    assert r.status_code == 403


def test_accounts_survive_restart_and_login_works(client, fresh_db):
    uid = register(client).json()["user_id"]
    from app.main import app
    with TestClient(app) as c2:                  # a new app lifespan: users are in the database now
        r = c2.post("/api/auth/login", json={"email": "OWNER@example.com", "password": "a long password"})
        assert r.status_code == 200 and r.json()["user_id"] == uid
        assert c2.post("/api/auth/login", json={"email": "owner@example.com", "password": "wrong password"}).status_code == 401


def test_another_user_id_in_the_path_is_refused(client):
    token = register(client).json()["token"]
    assert client.get("/api/agents/status/someone-else", headers=auth(token)).status_code == 403


def test_bad_token_is_refused(client):
    register(client)
    assert client.get("/api/auth/me", headers=auth("not-a-token")).status_code == 401


def test_keys_are_encrypted_and_never_returned(client):
    reply = register(client).json()
    token, uid = reply["token"], reply["user_id"]
    body = {"anthropic_key": "sk-ant-SECRET-VALUE", "kite_api_key": "kitekey", "watchlist": ["reliance", " tcs "]}
    assert client.post(f"/api/users/keys/{uid}", json=body, headers=auth(token)).status_code == 200
    status = client.get(f"/api/users/keys/{uid}", headers=auth(token)).json()
    assert status["anthropic_key"] is True and status["kite_access_token"] is False
    assert "SECRET" not in str(status)
    assert status["settings"]["watchlist"] == ["RELIANCE", "TCS"]

    import sqlite3
    from app.config import get_settings
    path = get_settings().database_url.split("///", 1)[1]
    raw = sqlite3.connect(path).execute("select anthropic_key_enc from user_keys").fetchone()[0]
    assert "SECRET" not in raw

    # Saving settings again without the key keeps the saved key.
    client.post(f"/api/users/keys/{uid}", json={"watchlist": ["INFY"]}, headers=auth(token))
    assert client.get(f"/api/users/keys/{uid}", headers=auth(token)).json()["anthropic_key"] is True


def test_settings_are_validated(client):
    reply = register(client).json()
    r = client.post(f"/api/users/keys/{reply['user_id']}", json={"risk_per_trade_pct": 20}, headers=auth(reply["token"]))
    assert r.status_code == 422


def test_agent_will_not_start_without_keys(client):
    reply = register(client).json()
    r = client.post(f"/api/agents/start/{reply['user_id']}", json={}, headers=auth(reply["token"]))
    assert r.status_code == 400 and "Anthropic" in r.json()["detail"]


def test_websocket_needs_the_users_token(client):
    reply = register(client).json()
    uid, token = reply["user_id"], reply["token"]
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect(f"/ws/{uid}") as ws:
            ws.receive_text()
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect(f"/ws/other-user?token={token}") as ws:
            ws.receive_text()
    with client.websocket_connect(f"/ws/{uid}?token={token}") as ws:
        ws.send_text('{"action": "approve_signal"}')
        msg = ws.receive_json()
        assert msg["event"] == "approval_result" and msg["data"]["ok"] is False


def test_history_comes_from_the_database(client):
    reply = register(client).json()
    r = client.get(f"/api/signals/history/{reply['user_id']}", headers=auth(reply["token"]))
    assert r.status_code == 200 and r.json() == {"signals": [], "total": 0}


def test_server_refuses_to_start_without_real_secrets(monkeypatch):
    from app.config import ConfigError, Settings
    with pytest.raises(ConfigError):
        Settings({"JWT_SECRET": "changeme-use-strong-secret-in-production", "ENCRYPTION_KEY": "x"})
    from cryptography.fernet import Fernet
    with pytest.raises(ConfigError):
        Settings({"JWT_SECRET": "x" * 40})                          # no ENCRYPTION_KEY
    s = Settings({"JWT_SECRET": "x" * 40, "ENCRYPTION_KEY": Fernet.generate_key().decode()})
    assert s.jwt_secret == "x" * 40
