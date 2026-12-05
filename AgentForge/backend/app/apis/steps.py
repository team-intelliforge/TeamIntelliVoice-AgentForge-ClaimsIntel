from fastapi import APIRouter

router = APIRouter(tags=["steps"])


@router.get("/steps")
def steps_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "steps"}
