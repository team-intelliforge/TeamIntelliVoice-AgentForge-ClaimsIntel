from fastapi import APIRouter
from pydantic import BaseModel

from app import gemini
from app.services import claims as svc

router = APIRouter(tags=["claims"])


class Claim(BaseModel):
    claim_id: str | None = None
    amount: float
    days_since_policy_start: int


@router.get("/claims")
def list_claims():
    return svc.list_claims()


@router.get("/claims/{claim_id}")
def get_claim(claim_id: str):
    return svc.get_claim(claim_id)


@router.post("/claims", status_code=201)
def file_claim(claim: Claim):
    out = svc.file_claim(claim.model_dump())
    out["explanation"] = gemini.get_client().generate(f"Explain {out['verdict']}")
    return out
