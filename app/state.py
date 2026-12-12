"""The single AgentManager and WebSocketHub for this process.

Run ONE server process (uvicorn --workers 1): the agents live in this process's
memory, so a second worker process would have its own, separate agents."""

from app.services.agent_manager import AgentManager
from app.services.websocket_hub import WebSocketHub

ws_hub = WebSocketHub()
agent_manager = AgentManager(ws_hub)

from app.us.runner import UsService  # noqa: E402

us_service = UsService(notify=ws_hub.send)
