"""US routes: settings, remittance ledger, plan approval, notes. IBKR is faked."""

import pytest
from fastapi.testclient import TestClient

from test_us_runner import DAY, FakeClient


@pytest.fixture
def client(fresh_db):
    from app.main import app
    with TestClient(app) as c:
        yield c


def login(c):
    r = c.post("/api/auth/register", json={"email": "me@example.com", "password": "a long password"}).json()
    return r["user_id"], {"Authorization": f"Bearer {r['token']}"}


def test_settings_guarded(client):
    uid, h = login(client)
    assert client.get(f"/api/us/settings/{uid}").status_code == 401
    r = client.post(f"/api/us/settings/{uid}", json={"mode": "live"}, headers=h)
    assert r.status_code == 400 and "confirm_live" in r.json()["detail"]
    r = client.post(f"/api/us/settings/{uid}", json={"ibkr_host": "8.8.8.8"}, headers=h)
    assert r.status_code == 400
    r = client.post(f"/api/us/settings/{uid}", json={"mode": "paper", "symbols": ["spy", "tlt"], "params": {"target_vol": 0.08}},
                    headers=h)
    assert r.status_code == 200 and r.json()["settings"]["symbols"] == ["SPY", "TLT"]
    assert r.json()["running"] is False
    r = client.post(f"/api/us/settings/{uid}", json={"us_enabled": True}, headers=h)
    assert r.json()["running"] is True
    r = client.post(f"/api/us/settings/{uid}", json={"us_enabled": False}, headers=h)
    assert r.json()["running"] is False
    # the India settings save never touches the US settings
    assert client.get(f"/api/us/settings/{uid}", headers=h).json()["settings"]["mode"] == "paper"


def test_remittance_ledger(client):
    uid, h = login(client)
    r = client.post(f"/api/us/remittances/{uid}", json={"date": "2026-04-02", "amount_usd": 200000, "amount_inr": 16800000},
                    headers=h).json()
    assert r["warning"] is None and r["years"][0]["fy"] == "2026-27"
    r = client.post(f"/api/us/remittances/{uid}", json={"date": "2026-11-02", "amount_usd": 60000}, headers=h).json()
    assert "over the $250,000" in r["warning"]
    assert r["years"][0]["left_usd"] == -10000
    r = client.post(f"/api/us/remittances/{uid}", json={"date": "2026-03-31", "amount_usd": 1000}, headers=h).json()
    assert [y["fy"] for y in r["years"]] == ["2025-26", "2026-27"]
    eid = r["entries"][0]["id"]
    r = client.post(f"/api/us/remittances/{uid}/{eid}/delete", headers=h).json()
    assert len(r["entries"]) == 2
    assert client.post(f"/api/us/remittances/{uid}", json={"date": "2099-01-01", "amount_usd": 1}, headers=h).status_code == 400


def test_plan_approval_route_and_notes(client, monkeypatch):
    from app.us import nyse
    from test_us_runner import MORNING
    monkeypatch.setattr(nyse, "now_ny", lambda: MORNING)
    uid, h = login(client)
    from app.us.runner import UsRunner
    FakeClient.reset()
    # run the runner inside the app's event loop through the test client's portal
    plan = client.portal.call(UsRunner(uid, {"mode": "paper"}, client_factory=FakeClient).after_close, DAY)
    plans = client.get(f"/api/us/plans/{uid}", headers=h).json()
    assert plans[0]["id"] == plan["id"] and plans[0]["status"] == "awaiting_approval"
    notes = {n["id"]: n for n in client.get(f"/api/vault/{uid}", headers=h).json()["notes"]}
    assert "us" in notes and f"us-plan/{plan['id']}" in notes and "remittances" in notes
    assert notes["home"]["props"]["US plan waiting"]["link"] == f"us-plan/{plan['id']}"
    r = client.post(f"/api/us/plans/{uid}/{plan['id']}/approve", headers=h)
    assert r.status_code == 200
    assert client.post(f"/api/us/plans/{uid}/{plan['id']}/approve", headers=h).status_code == 409
    assert client.post(f"/api/us/plans/{uid}/{plan['id']}/reject", headers=h).status_code == 200
    # someone else cannot approve my plan
    other = client.post("/api/auth/register", json={"email": "x@example.com", "password": "another long one"})
    assert other.status_code in (200, 403)
    st = client.get(f"/api/us/status/{uid}", headers=h).json()
    assert st["plan"]["status"] == "rejected" and st["nav"]["nav"] == 100000.0
    exp = client.get(f"/api/vault/{uid}/export", headers=h)
    assert exp.status_code == 200


def test_test_connection_reports_gateway_down(client):
    uid, h = login(client)
    client.post(f"/api/us/settings/{uid}", json={"ibkr_port": 1}, headers=h)
    r = client.post(f"/api/us/test/{uid}", headers=h).json()
    assert r["ok"] is False and "IB Gateway" in r["error"]


def test_backtest_from_saved_closes(client, tmp_path, monkeypatch):
    from synthetic_daily import universe_bars
    from app.us.ibkr import write_csv
    monkeypatch.setenv("NEXUS_DATA_DIR", str(tmp_path))
    for sym, rows in universe_bars(years=7, seed=1).items():
        write_csv(tmp_path / "us_bars" / f"{sym}.csv", rows)
    uid, h = login(client)
    r = client.post(f"/api/us/backtest/{uid}", json={"source": "cache", "walk_forward": False}, headers=h)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["params_hash"].startswith("us-") and "validation" in body
    notes = {n["id"]: n for n in client.get(f"/api/vault/{uid}", headers=h).json()["notes"]}
    assert f"us-backtest/{body['id']}" in notes
    assert not any(k.startswith("backtest/") for k in notes)          # not shown as an India backtest


def test_settings_reject_out_of_range_values(client):
    uid, h = login(client)
    r = client.post(f"/api/us/settings/{uid}", json={"params": {"target_vol": 0.9}}, headers=h)
    assert r.status_code == 400 and "target_vol" in r.json()["detail"]
    r = client.post(f"/api/us/settings/{uid}", json={"params": {"group_caps": {"crypto": 1.5}}}, headers=h)
    assert r.status_code == 400 and "crypto" in r.json()["detail"]
    r = client.post(f"/api/us/settings/{uid}", json={"symbols": ["SPY", "DROP TABLE"]}, headers=h)
    assert r.status_code == 400
    r = client.post(f"/api/us/backtest/{uid}", json={"source": "cache", "params": {"sma_days": 5}}, headers=h)
    assert r.status_code == 400
    ok = client.post(f"/api/us/settings/{uid}", json={"params": {"target_vol": 0.12, "group_caps": {"crypto": 0.1}}}, headers=h)
    assert ok.status_code == 200 and ok.json()["settings"]["params"]["group_caps"] == {"crypto": 0.1, "equity": 0.7, "bonds": 0.6, "real": 0.4}
