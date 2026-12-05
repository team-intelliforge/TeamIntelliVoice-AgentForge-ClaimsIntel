"""Mock 'database'. Claims live in a Firestore-shaped in-memory client (see firestore_client.py);
swap `get_db()` for the real Cloud Firestore client in production. Resets on restart."""
from app.seed.claims_seed import seed_claims
from app.storage.firestore_client import get_db

db = get_db()
for _id, _claim in seed_claims().items():
    db.collection("claims").document(_id).set(_claim)

CLAIMS = db.collection("claims")._store  # dict view of the "claims" collection
TOKENS: dict[str, str] = {}
