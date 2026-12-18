"""Conservative composite failure classification."""

def classify_composite(*, call_category=None, transport_error=None, observed_effect="unknown"):
    if transport_error and call_category:
        return {"category": call_category, "secondary_layer": "transport_shutdown", "status": "partial_failure", "requires_replay": True}
    if transport_error:
        return {"category": "TRANSIENT_TRANSPORT", "secondary_layer": None, "status": "call_failure", "requires_replay": True}
    if call_category:
        return {"category": call_category, "secondary_layer": None, "status": "call_failure", "requires_replay": False}
    return {"category": "UNKNOWN", "secondary_layer": None, "status": "unknown", "requires_replay": True}
