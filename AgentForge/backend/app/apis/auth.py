from fastapi import APIRouter

router = APIRouter(tags=["auth"])


@router.post("/auth/login")
def login():
    """Mock: accepts anything and returns a fake token."""
    return {"token": "mock-token", "role": "sme", "mock": True}
