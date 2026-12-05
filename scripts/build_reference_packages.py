"""Helper script: build reference packages.

Mock: simplified stand-in; the production implementation is not published.
"""


def run(*args, **kwargs) -> dict:
    return {"mock": True, "module": __name__}
