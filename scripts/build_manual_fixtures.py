"""Helper script: build manual fixtures.

Mock: simplified stand-in; the production implementation is not published.
"""


def run(*args, **kwargs) -> dict:
    return {"mock": True, "module": __name__}
