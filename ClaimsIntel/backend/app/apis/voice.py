from fastapi import APIRouter, WebSocket

from app.voice.relay import run_session

router = APIRouter(tags=["voice"])
ws_router = APIRouter()


@router.get("/voice/status")
def voice_status():
    return {"mock": True, "enabled": True}


@ws_router.websocket("/ws/voice")
async def voice_ws(ws: WebSocket):
    await run_session(ws)
