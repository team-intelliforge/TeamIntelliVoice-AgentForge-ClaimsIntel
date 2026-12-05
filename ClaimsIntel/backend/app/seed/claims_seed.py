"""Fake demo data."""
import itertools

MOCK_USERS = {
    "demo.filer": {"password": "demo123", "role": "filer"},
    "demo.reviewer": {"password": "demo123", "role": "reviewer"},
}
_ids = itertools.count(1004)


def seed_claims() -> dict[str, dict]:
    rows = [("CLM-1001", 1200, 400, "approve"), ("CLM-1002", 90000, 365, "flag"), ("CLM-1003", 3500, 10, "flag")]
    return {c: {"claim_id": c, "amount": a, "days_since_policy_start": d, "verdict": v} for c, a, d, v in rows}


def next_claim_id() -> str:
    return f"CLM-{next(_ids)}"
