from fastapi import APIRouter

router = APIRouter(tags=["packages"])


@router.get("/packages")
def packages_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "packages"}
