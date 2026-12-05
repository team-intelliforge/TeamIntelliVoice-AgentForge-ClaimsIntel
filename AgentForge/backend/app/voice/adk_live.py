"""ADK-style live agent wiring (MOCK). Real setup would build an agent with tools and run it
over a Gemini Live session; here the agent just names its tools."""
from app.voice.live import MockLiveSession, connect


def build_live_agent(tools: list[str] | None = None) -> tuple[MockLiveSession, list[str]]:
    return connect(), tools or []
