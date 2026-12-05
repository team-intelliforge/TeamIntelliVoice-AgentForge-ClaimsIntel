from fastapi import APIRouter

router = APIRouter(tags=["users"])


@router.get("/users")
def users_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "users"}
