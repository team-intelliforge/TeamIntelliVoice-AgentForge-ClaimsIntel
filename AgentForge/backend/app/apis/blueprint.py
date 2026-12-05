from fastapi import APIRouter

router = APIRouter(tags=["blueprint"])


@router.get("/blueprint")
def blueprint_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "blueprint"}
