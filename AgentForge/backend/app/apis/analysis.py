from fastapi import APIRouter

router = APIRouter(tags=["analysis"])


@router.get("/analysis")
def analysis_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "analysis"}
