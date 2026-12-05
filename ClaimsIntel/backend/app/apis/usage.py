from fastapi import APIRouter

router = APIRouter(tags=["usage"])


@router.get("/usage")
def usage_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "usage"}
