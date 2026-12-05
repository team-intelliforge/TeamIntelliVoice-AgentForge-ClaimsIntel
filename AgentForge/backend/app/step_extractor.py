"""Placeholder extraction: one step per non-empty line. (Real pipeline is not published.)"""


def extract_steps(text: str) -> list[dict]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return [{"id": f"step{i + 1}", "description": ln} for i, ln in enumerate(lines)]
