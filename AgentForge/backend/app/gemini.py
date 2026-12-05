"""LLM client interface with a scripted fake, so the sample runs without any API key."""
from typing import Protocol


class LLMClient(Protocol):
    def generate(self, prompt: str) -> str: ...


class FakeLLM:
    def generate(self, prompt: str) -> str:
        return f"[fake-llm] received {len(prompt)} characters"


_client: LLMClient | None = None


def init_gemini(fake: bool = True) -> None:
    global _client
    if not fake:
        raise NotImplementedError("Plug in your own provider client here.")
    _client = FakeLLM()


def get_client() -> LLMClient:
    return _client or FakeLLM()


def reset_gemini() -> None:
    global _client
    _client = None
