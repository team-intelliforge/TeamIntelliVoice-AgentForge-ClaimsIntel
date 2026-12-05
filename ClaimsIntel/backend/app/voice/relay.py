"""Mock voice relay: bridges a WebSocket to a (mock) Gemini Live session. No audio, no model."""
from fastapi import WebSocket

from app.voice.live import connect


async def run_session(ws: WebSocket) -> None:
    await ws.accept()
    session = connect()
    await ws.send_json({"type": "ready", "model": session.model})
    try:
        while True:
            heard = await ws.receive_text()
            await session.send_text(f"You said: {heard}")
            async for msg in session.receive():
                await ws.send_json({"type": "reply", "text": msg["text"]})
    except Exception:
        pass
