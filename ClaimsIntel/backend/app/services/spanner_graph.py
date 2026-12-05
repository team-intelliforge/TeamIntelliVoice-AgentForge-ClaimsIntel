"""Spanner Graph model (MOCK): DDL and GQL kept as documentation, executed against an in-memory graph.

Real setup (not wired in this sample): Cloud Spanner with a property graph, queried via GQL.
"""

DDL = """
CREATE PROPERTY GRAPH ClaimGraph
  NODE TABLES (Claimants, Claims, Hospitals)
  EDGE TABLES (
    ClaimantFiled  SOURCE KEY (claimant_id) REFERENCES Claimants
                   DESTINATION KEY (claim_id) REFERENCES Claims,
    ClaimAtHospital SOURCE KEY (claim_id) REFERENCES Claims
                    DESTINATION KEY (hospital_id) REFERENCES Hospitals
  );
"""

GQL_RELATED_CLAIMS = """
GRAPH ClaimGraph
MATCH (c:Claims {claim_id: @claim_id})<-[:ClaimantFiled]-(p:Claimants)-[:ClaimantFiled]->(other:Claims)
WHERE other.claim_id != c.claim_id
RETURN other.claim_id
"""

# (claimant, claim) edges for the mock graph
MOCK_EDGES = [("P-1", "CLM-1001"), ("P-1", "CLM-1002"), ("P-2", "CLM-1003")]


def related_claims(claim_id: str) -> list[str]:
    """Mock of GQL_RELATED_CLAIMS: other claims filed by the same claimant."""
    owners = {p for p, c in MOCK_EDGES if c == claim_id}
    return [c for p, c in MOCK_EDGES if p in owners and c != claim_id]
