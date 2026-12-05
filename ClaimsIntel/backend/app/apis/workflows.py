from fastapi import APIRouter

router = APIRouter(tags=["workflows"])


@router.get("/workflows")
def workflows_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "workflows"}
