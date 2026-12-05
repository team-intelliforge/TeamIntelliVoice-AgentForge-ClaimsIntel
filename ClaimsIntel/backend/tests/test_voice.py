from fastapi.testclient import TestClient

from app import init_app


def test_voice_websocket():
    with TestClient(init_app()).websocket_connect("/ws/voice") as ws:
        assert ws.receive_json()["type"] == "ready"
        ws.send_text("hello")
        assert "mock live" in ws.receive_json()["text"]
