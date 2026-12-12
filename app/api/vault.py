from fastapi import APIRouter, Depends
from fastapi.responses import Response

from app.models.database import User
from app.security import current_user, same_user
from app.state import agent_manager
from app.trading import vault

router = APIRouter()


async def _notes(user_id: str) -> list[dict]:
    return await vault.build(user_id, agent_manager.status(user_id), await agent_manager.risk_status(user_id))


@router.get("/vault/{user_id}")
async def get_vault(user_id: str, user: User = Depends(current_user)):
    """Every note with its properties, sections, links and backlinks."""
    same_user(user_id, user)
    return {"notes": await _notes(user.id)}


@router.get("/vault/{user_id}/export")
async def export_vault(user_id: str, user: User = Depends(current_user)):
    """The same notes as an Obsidian vault (markdown with [[links]]), zipped."""
    same_user(user_id, user)
    data = vault.vault_zip(await _notes(user.id))
    return Response(data, media_type="application/zip",
                    headers={"Content-Disposition": 'attachment; filename="nexus-vault.zip"'})
