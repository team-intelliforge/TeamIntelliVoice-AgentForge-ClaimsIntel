from fastapi import APIRouter

router = APIRouter(tags=["interview"])


@router.get("/interview")
def interview_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "interview"}
