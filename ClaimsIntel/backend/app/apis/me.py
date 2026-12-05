from fastapi import APIRouter

router = APIRouter(tags=["me"])


@router.get("/me")
def me_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "me"}
