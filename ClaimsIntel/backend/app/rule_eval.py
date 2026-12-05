"""Toy rule evaluation: first matching rule wins. (Production engine is not published.)"""

OPS = {">": lambda a, b: a > b, "<": lambda a, b: a < b, "==": lambda a, b: a == b}

SAMPLE_RULES = [
    {"field": "amount", "op": ">", "value": 50000, "outcome": "flag"},
    {"field": "days_since_policy_start", "op": "<", "value": 30, "outcome": "flag"},
]


def evaluate(claim: dict, rules: list[dict] = SAMPLE_RULES) -> dict:
    for rule in rules:
        if OPS[rule["op"]](claim[rule["field"]], rule["value"]):
            return {"verdict": rule["outcome"], "matched": rule}
    return {"verdict": "approve", "matched": None}
