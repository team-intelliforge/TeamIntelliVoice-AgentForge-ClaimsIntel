from fastapi import APIRouter

router = APIRouter(tags=["sources"])


@router.get("/sources")
def sources_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "sources"}
