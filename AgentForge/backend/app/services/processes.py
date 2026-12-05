"""Process service (mock): create from a manual, approve, export. In-memory only."""
from app import gemini
from app.step_extractor import extract_steps
from app.storage.db import PROCESSES
from app.utils.errors import AppError


def create(name: str, text: str) -> dict:
    pid = len(PROCESSES) + 1
    PROCESSES[pid] = {
        "id": pid,
        "name": name,
        "stage": "draft",
        "steps": extract_steps(text),
        "summary": gemini.get_client().generate(text),
    }
    return PROCESSES[pid]


def get(pid: int) -> dict:
    if pid not in PROCESSES:
        raise AppError("process.not_found", "process not found", 404)
    return PROCESSES[pid]


def approve(pid: int) -> dict:
    get(pid)["stage"] = "approved"
    return PROCESSES[pid]


def export(pid: int) -> dict:
    p = get(pid)
    if p["stage"] != "approved":
        raise AppError("process.not_approved", "approve the process before exporting", 409)
    return {"name": p["name"], "version": "1.0", "steps": p["steps"]}
