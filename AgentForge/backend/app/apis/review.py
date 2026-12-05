from fastapi import APIRouter

router = APIRouter(tags=["review"])


@router.get("/review")
def review_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "review"}
