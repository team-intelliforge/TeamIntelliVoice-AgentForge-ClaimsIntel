from fastapi.testclient import TestClient

from app import init_app

client = TestClient(init_app())


def test_flags_large_amount():
    r = client.post("/api/v1/claims", json={"claim_id": "C1", "amount": 90000, "days_since_policy_start": 400})
    assert r.status_code == 201 and r.json()["verdict"] == "flag"


def test_filed_claim_is_listed_with_generated_id():
    cid = client.post("/api/v1/claims", json={"amount": 1000, "days_since_policy_start": 400}).json()["claim_id"]
    assert client.get(f"/api/v1/claims/{cid}").json()["verdict"] == "approve"


def test_seeded_claims_and_404():
    assert len(client.get("/api/v1/claims").json()) >= 3
    assert client.get("/api/v1/claims/NOPE").status_code == 404


def test_login():
    ok = client.post("/api/v1/auth/login", json={"username": "demo.filer", "password": "demo123"})
    assert ok.json()["role"] == "filer"
    assert client.post("/api/v1/auth/login", json={"username": "demo.filer", "password": "x"}).status_code == 401


def test_health_and_correlation_id():
    r = client.get("/healthz", headers={"X-Correlation-ID": "abc"})
    assert r.json()["status"] == "ok" and r.headers["X-Correlation-ID"] == "abc"
