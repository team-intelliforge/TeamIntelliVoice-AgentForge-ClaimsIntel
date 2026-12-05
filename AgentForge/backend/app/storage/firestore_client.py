"""Firestore access layer (MOCK).

Mirrors the shape of the Cloud Firestore Python client (collection -> document -> set/get/update)
backed by plain dicts, so services can be written against the Firestore API without a GCP project.

Real setup (not wired in this sample):
    pip install google-cloud-firestore
    from google.cloud import firestore
    client = firestore.Client(project=settings.FIRESTORE_PROJECT, database=settings.FIRESTORE_DATABASE)
"""
from typing import Any


class MockDocument:
    def __init__(self, store: dict, doc_id: str):
        self._store, self.id = store, doc_id

    def set(self, data: dict[str, Any]) -> None:
        self._store[self.id] = dict(data)

    def update(self, data: dict[str, Any]) -> None:
        self._store[self.id].update(data)

    def get(self) -> dict | None:
        return self._store.get(self.id)


class MockCollection:
    def __init__(self, store: dict):
        self._store = store

    def document(self, doc_id: str) -> MockDocument:
        return MockDocument(self._store, doc_id)

    def stream(self) -> list[dict]:
        return list(self._store.values())


class MockFirestore:
    def __init__(self):
        self._data: dict[str, dict] = {}

    def collection(self, name: str) -> MockCollection:
        return MockCollection(self._data.setdefault(name, {}))


_client: MockFirestore | None = None


def get_db(backend: str = "mock") -> MockFirestore:
    """Return the database client. Only the mock backend exists in this sample."""
    global _client
    if backend == "firestore":
        raise NotImplementedError("Cloud Firestore is not wired in this sample; use DB_BACKEND=mock.")
    _client = _client or MockFirestore()
    return _client
