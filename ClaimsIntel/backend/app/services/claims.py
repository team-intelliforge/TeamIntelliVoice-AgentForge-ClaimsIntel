"""Claim service (mock): file and read claims from the in-memory store."""
from app.seed.claims_seed import next_claim_id
from app.storage.db import CLAIMS
from app.rule_eval import evaluate
from app.utils.errors import AppError


def list_claims() -> list[dict]:
    return list(CLAIMS.values())


def get_claim(claim_id: str) -> dict:
    if claim_id not in CLAIMS:
        raise AppError("claim.not_found", "claim not found", 404)
    return CLAIMS[claim_id]


def file_claim(data: dict) -> dict:
    data["claim_id"] = data.get("claim_id") or next_claim_id()
    result = evaluate(data)
    data["verdict"] = result["verdict"]
    CLAIMS[data["claim_id"]] = data
    return {**data, "matched": result["matched"]}
