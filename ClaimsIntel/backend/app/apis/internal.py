from fastapi import APIRouter

from app.services import geo, geocode, graph

router = APIRouter(tags=["internal"])


@router.get("/internal")
def internal_info():
    return {"mock": True, "area": "internal"}


@router.get("/geo/geocode")
def geocode_address(address: str):
    """Mock of Google Maps geocoding."""
    return geocode.geocode(address)


@router.get("/geo/distance")
def distance(a: str, b: str):
    pa, pb = geocode.geocode(a), geocode.geocode(b)
    return {"km": geo.distance_km((pa["lat"], pa["lng"]), (pb["lat"], pb["lng"])), "mock": True}


@router.get("/claims/{claim_id}/graph")
def claim_graph(claim_id: str):
    """Mock of a Spanner Graph (GQL) link query."""
    return graph.link_summary(claim_id)
