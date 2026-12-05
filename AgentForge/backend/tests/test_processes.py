from fastapi.testclient import TestClient

from app import init_app

client = TestClient(init_app())


def test_create_approve_export():
    r = client.post("/api/v1/processes", json={"name": "m", "text": "Receive claim\nCheck policy"})
    pid = r.json()["id"]
    assert len(r.json()["steps"]) == 2
    assert client.get(f"/api/v1/processes/{pid}/export").status_code == 409
    client.post(f"/api/v1/processes/{pid}/approve")
    assert client.get(f"/api/v1/processes/{pid}/export").json()["version"] == "1.0"


def test_unknown_process_404():
    assert client.post("/api/v1/processes/999/approve").status_code == 404
