from fastapi.testclient import TestClient

from app import init_app
from app.services.spanner_graph import GQL_RELATED_CLAIMS, related_claims
from app.storage.firestore_client import MockFirestore

client = TestClient(init_app())


def test_firestore_shaped_mock():
    db = MockFirestore()
    db.collection("c").document("1").set({"a": 1})
    db.collection("c").document("1").update({"b": 2})
    assert db.collection("c").document("1").get() == {"a": 1, "b": 2}


def test_spanner_graph_mock():
    assert "MATCH" in GQL_RELATED_CLAIMS
    assert related_claims("CLM-1001") == ["CLM-1002"]
    assert client.get("/api/v1/claims/CLM-1003/graph").json()["linked"] is False


def test_maps_mock():
    assert client.get("/api/v1/geo/geocode", params={"address": "Pune, MH"}).json()["lat"] == 18.5204
    assert client.get("/api/v1/geo/distance", params={"a": "Pune", "b": "Mumbai"}).json()["km"] > 100
