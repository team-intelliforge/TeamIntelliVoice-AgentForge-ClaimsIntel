"""Graph engine switch. GRAPH_BACKEND=mock (default) uses the in-memory graph;
"spanner" would use Cloud Spanner Graph (not wired in this sample)."""
from app.services import spanner_graph


def related_claims(claim_id: str, backend: str = "mock") -> list[str]:
    if backend == "spanner":
        raise NotImplementedError("Cloud Spanner Graph is not wired in this sample.")
    return spanner_graph.related_claims(claim_id)
