import logging
from typing import Dict

from app.agents.worker import AgentWorker
from app.models.database import session_factory
from app.trading.news import make_news
from app.trading.store import Store

logger = logging.getLogger("tradeagent.manager")


class AgentManager:
    def __init__(self, ws_hub=None):
        self.ws_hub = ws_hub
        self._workers: Dict[str, AgentWorker] = {}

    async def start_agent(self, user_id: str, config: dict | None = None) -> AgentWorker:
        """Starts the user's agent with their saved keys and settings. Raises ValueError with
        the reasons when it cannot start (missing keys, bad settings)."""
        if user_id in self._workers:
            return self._workers[user_id]
        if config is None:
            from app.api.users import load_agent_config
            async with session_factory()() as session:
                config = await load_agent_config(session, user_id)
        worker = AgentWorker(user_id=user_id, config=config, ws_hub=self.ws_hub,
                             store=Store(user_id), news=make_news(config.get("news_api_key", "")))
        await worker.start()
        self._workers[user_id] = worker
        logger.info("Agent started")
        return worker

    async def stop_agent(self, user_id: str):
        worker = self._workers.pop(user_id, None)
        if worker:
            await worker.stop()

    async def stop_all(self):
        for uid in list(self._workers):
            await self.stop_agent(uid)

    def get(self, user_id: str) -> AgentWorker | None:
        return self._workers.get(user_id)

    async def approve(self, user_id: str, signal_id: str | None = None) -> tuple[bool, str]:
        worker = self._workers.get(user_id)
        if not worker:
            return False, "The agent is not running"
        return await worker.approve(signal_id)

    async def reject(self, user_id: str, signal_id: str) -> bool:
        worker = self._workers.get(user_id)
        return bool(worker) and await worker.reject(signal_id)

    def status(self, user_id: str) -> dict:
        worker = self._workers.get(user_id)
        if not worker:
            return {"running": False, "last_signal": None, "pnl_today": 0.0, "trades_today": 0,
                    "pending": [], "open_positions": []}
        return worker.status()

    def count(self) -> int:
        return len(self._workers)

    async def kill(self, user_id: str, reason: str, flatten: bool = False) -> dict:
        worker = self._workers.get(user_id)
        if worker:
            await worker.kill(reason, flatten)
            return {**worker.engine.status(), "agent_running": True}
        store = Store(user_id)
        await store.set_risk_state(True, reason)
        await store.audit("kill_switch", {"reason": reason, "flatten": flatten, "agent_running": False})
        return {"halted": True, "reason": reason, "agent_running": False,
                "note": "The agent was not running; it will not place orders until you resume."}

    async def resume(self, user_id: str) -> dict:
        worker = self._workers.get(user_id)
        if worker:
            await worker.resume()
            return {**worker.engine.status(), "agent_running": True}
        store = Store(user_id)
        await store.set_risk_state(False, "")
        await store.audit("resumed", {"agent_running": False})
        return {"halted": False, "reason": "", "agent_running": False}

    async def risk_status(self, user_id: str) -> dict:
        worker = self._workers.get(user_id)
        if worker:
            return {**worker.engine.status(), "agent_running": True}
        state = await Store(user_id).get_risk_state() or {"halted": False, "reason": ""}
        return {**state, "agent_running": False}
