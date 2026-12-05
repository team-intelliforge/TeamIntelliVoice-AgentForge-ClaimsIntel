"""Gemini Live API session setup (MOCK).

Real setup (not wired in this sample), using the google-genai SDK:

    from google import genai
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    config = {"response_modalities": ["AUDIO"], "system_instruction": "..."}
    async with client.aio.live.connect(model=settings.GEMINI_LIVE_MODEL, config=config) as session:
        await session.send_realtime_input(audio=...)
        async for message in session.receive(): ...

The mock below keeps the same connect / send / receive shape without a network call.
"""
from collections.abc import AsyncIterator

LIVE_CONFIG = {"response_modalities": ["AUDIO"], "input_audio_transcription": {}, "output_audio_transcription": {}}


class MockLiveSession:
    def __init__(self, model: str, config: dict | None = None):
        self.model, self.config, self._pending = model, config or LIVE_CONFIG, []

    async def send_text(self, text: str) -> None:
        self._pending.append(text)

    async def receive(self) -> AsyncIterator[dict]:
        while self._pending:
            yield {"type": "transcript", "text": f"(mock live:{self.model}) {self._pending.pop(0)}"}


def connect(model: str = "gemini-live-model-name", fake: bool = True) -> MockLiveSession:
    if not fake:
        raise NotImplementedError("Plug in the Gemini Live API client here.")
    return MockLiveSession(model)
