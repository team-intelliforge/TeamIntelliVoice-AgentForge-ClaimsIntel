from fastapi import APIRouter

router = APIRouter(tags=["agentic"])


@router.get("/agentic")
def agentic_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "agentic"}
