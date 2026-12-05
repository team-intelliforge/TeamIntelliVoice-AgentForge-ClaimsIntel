"""Link-analysis helpers over the graph engine (mock)."""
from app.services.graph_engine import related_claims


def link_summary(claim_id: str) -> dict:
    related = related_claims(claim_id)
    return {"claim_id": claim_id, "related": related, "linked": bool(related)}
