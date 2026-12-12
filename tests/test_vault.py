"""Linked notes, the Obsidian export and the dashboard files."""

import asyncio
import io
import zipfile
from datetime import datetime

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(fresh_db):
    from app.main import app
    with TestClient(app) as c:
        yield c


def login(c):
    r = c.post("/api/auth/register", json={"email": "me@example.com", "password": "a long password"}).json()
    return r["user_id"], {"Authorization": f"Bearer {r['token']}"}


def seed(uid):
    from app.models.database import Signal, Trade, session_factory

    async def go():
        async with session_factory()() as s:
            s.add(Signal(id="s1", user_id=uid, symbol="TCS", action="BUY", entry=100, sl=98, target=104, qty=10,
                         confidence=100, reasoning="EMA9 crossed above EMA21", status="executed",
                         created_at=datetime(2026, 12, 11, 5, 0)))
            s.add(Trade(id="t1", user_id=uid, signal_id="s1", mode="paper", symbol="TCS", side="BUY", qty=10, entry_price=100,
                        sl=98, target=104, exit_price=98, exit_reason="stoploss", pnl=-20, charges=5, status="closed",
                        opened_at=datetime(2026, 12, 11, 5, 0), closed_at=datetime(2026, 12, 11, 5, 30)))
            await s.commit()
    asyncio.run(go())


def test_every_trade_links_back_to_its_signal_stock_and_day(client):
    uid, h = login(client)
    client.post(f"/api/users/keys/{uid}", headers=h, json={"watchlist": ["TCS"]})
    seed(uid)
    notes = {n["id"]: n for n in client.get(f"/api/vault/{uid}", headers=h).json()["notes"]}
    trade = notes["trade/t1"]
    assert set(trade["links"]) >= {"signal/s1", "symbol/TCS", "day/2026-12-11"}
    assert trade["props"]["Net P&L"] == "-₹25.00"                   # 20 loss + 5 charges, sign before the rupee
    assert "trade/t1" in notes["signal/s1"]["backlinks"]
    assert "trade/t1" in notes["symbol/TCS"]["links"] or "trade/t1" in notes["symbol/TCS"]["backlinks"]
    assert any(n.startswith("strategy/") for n in notes["home"]["links"])
    assert notes["audit"]["props"]["Chain"] == "intact"


def test_links_never_point_to_missing_notes(client):
    uid, h = login(client)
    seed(uid)
    notes = client.get(f"/api/vault/{uid}", headers=h).json()["notes"]
    ids = {n["id"] for n in notes}
    for n in notes:
        assert set(n["links"]) <= ids and set(n["backlinks"]) <= ids


def test_obsidian_export_has_wikilinks_and_frontmatter(client):
    uid, h = login(client)
    seed(uid)
    r = client.get(f"/api/vault/{uid}/export", headers=h)
    assert r.status_code == 200 and r.headers["content-type"] == "application/zip"
    z = zipfile.ZipFile(io.BytesIO(r.content))
    names = z.namelist()
    assert "NEXUS/Home.md" in names and "NEXUS/README.md" in names
    trade = next(n for n in names if n.startswith("NEXUS/Trades/"))
    text = z.read(trade).decode()
    assert text.startswith("---\ntype: trade") and "[[Stocks/TCS|TCS]]" in text and "[[Signals/" in text


def test_vault_needs_login_and_own_account(client):
    uid, h = login(client)
    assert client.get(f"/api/vault/{uid}").status_code == 401
    assert client.get("/api/vault/other", headers=h).status_code == 403
    assert client.get(f"/api/vault/{uid}/export").status_code == 401


def test_dashboard_is_served_with_a_strict_content_policy(client):
    r = client.get("/", follow_redirects=False)
    assert r.status_code in (302, 307) and r.headers["location"] == "/ui/"
    page = client.get("/ui/")
    assert page.status_code == 200 and "app.js" in page.text
    csp = page.headers["content-security-policy"]
    assert "script-src 'self'" in csp and "unsafe-inline" not in csp and "frame-ancestors 'none'" in csp
    assert client.get("/ui/app.js").status_code == 200 and client.get("/ui/style.css").status_code == 200


def test_dashboard_never_injects_html():
    from pathlib import Path
    js = (Path(__file__).resolve().parents[1] / "app" / "ui" / "app.js").read_text()
    assert "innerHTML" not in js and "insertAdjacentHTML" not in js and "eval(" not in js
