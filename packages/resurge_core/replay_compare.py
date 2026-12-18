"""Compare replay decisions while preserving composite failure layers."""

def compare_decisions(expected: dict, actual: dict) -> dict:
    keys = ("category", "status", "action", "automatic_retry")
    differences = {key: {"expected": expected.get(key), "actual": actual.get(key)} for key in keys if expected.get(key) != actual.get(key)}
    return {"match": not differences, "differences": differences}
