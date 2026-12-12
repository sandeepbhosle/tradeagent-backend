"""
Append-only, hash-chained audit log. Each event stores the hash of the previous one, so any
later edit or deletion in the database breaks the chain and `verify` reports where.
The app never updates or deletes audit rows.
"""

import asyncio
import hashlib
import json
from datetime import datetime

from sqlalchemy import select

from app.models.database import AuditEvent, session_factory, utcnow

GENESIS = "0" * 64
_lock = asyncio.Lock()      # one writer at a time keeps the chain linear (single process)


def _digest(prev_hash: str, kind: str, payload_json: str, created_at: datetime) -> str:
    return hashlib.sha256(f"{prev_hash}|{kind}|{payload_json}|{created_at.isoformat()}".encode()).hexdigest()


async def append(user_id: str, kind: str, payload: dict) -> str:
    payload_json = json.dumps(payload, sort_keys=True, default=str)
    async with _lock:
        async with session_factory()() as s:
            last = (await s.execute(select(AuditEvent).where(AuditEvent.user_id == user_id)
                                    .order_by(AuditEvent.seq.desc()).limit(1))).scalar_one_or_none()
            prev = last.hash if last else GENESIS
            now = utcnow()
            h = _digest(prev, kind, payload_json, now)
            s.add(AuditEvent(user_id=user_id, kind=kind, payload_json=payload_json, prev_hash=prev, hash=h, created_at=now))
            await s.commit()
            return h


async def events(user_id: str, limit: int = 200) -> list[dict]:
    async with session_factory()() as s:
        rows = (await s.execute(select(AuditEvent).where(AuditEvent.user_id == user_id)
                                .order_by(AuditEvent.seq.desc()).limit(limit))).scalars().all()
    return [{"seq": r.seq, "kind": r.kind, "payload": json.loads(r.payload_json), "at": r.created_at.isoformat(),
             "hash": r.hash} for r in rows]


async def verify(user_id: str) -> dict:
    async with session_factory()() as s:
        rows = (await s.execute(select(AuditEvent).where(AuditEvent.user_id == user_id)
                                .order_by(AuditEvent.seq))).scalars().all()
    prev = GENESIS
    for r in rows:
        if r.prev_hash != prev or _digest(prev, r.kind, r.payload_json, r.created_at) != r.hash:
            return {"ok": False, "events": len(rows), "broken_at_seq": r.seq}
        prev = r.hash
    return {"ok": True, "events": len(rows)}
