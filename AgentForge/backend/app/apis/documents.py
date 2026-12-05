from fastapi import APIRouter

router = APIRouter(tags=["documents"])


@router.get("/documents")
def documents_info():
    """Mock: simplified stand-in; the production implementation is not published."""
    return {"mock": True, "area": "documents"}
