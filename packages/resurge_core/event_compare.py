"""Compare normalized events across independent adapters."""

_COMPARABLE = ("server_ref", "tool_ref", "error_code", "request_digest", "idempotency", "observed_effect")

def compare_normalized(left: dict, right: dict) -> dict:
    differences = {key: {"left": left.get(key), "right": right.get(key)} for key in _COMPARABLE if left.get(key) != right.get(key)}
    return {"match": not differences, "differences": differences, "compared_fields": list(_COMPARABLE)}
