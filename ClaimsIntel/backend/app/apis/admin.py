from fastapi import APIRouter

router = APIRouter(tags=["admin"])


@router.get("/admin")
def admin_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "admin"}
