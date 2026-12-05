from fastapi import APIRouter
from pydantic import BaseModel

from app.services import processes as svc
from app.storage.db import PROCESSES

router = APIRouter(tags=["processes"])


class Manual(BaseModel):
    name: str
    text: str


@router.post("/processes", status_code=201)
def create_process(manual: Manual):
    return svc.create(manual.name, manual.text)


@router.get("/processes")
def list_processes():
    return list(PROCESSES.values())


@router.post("/processes/{pid}/approve")
def approve(pid: int):
    return svc.approve(pid)


@router.get("/processes/{pid}/export")
def export(pid: int):
    return svc.export(pid)
