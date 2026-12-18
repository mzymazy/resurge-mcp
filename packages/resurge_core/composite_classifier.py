"""Conservative classifier for layered call and transport failures."""

def classify_layers(call_error=None, transport_error=None, observed_effect="unknown"):
    if call_error is None and transport_error is None:
        return {"category": "UNKNOWN", "status": "unknown", "requires_replay": True}
    call_category = call_error.get("category") if isinstance(call_error, dict) else None
    if call_error and transport_error:
        return {"category": call_category or "UNKNOWN", "status": "partial_failure", "secondary_layer": "transport_shutdown", "requires_replay": True, "automatic_retry": False}
    if call_error:
        return {"category": call_category or "UNKNOWN", "status": "call_failure", "requires_replay": call_category is None, "automatic_retry": False}
    return {"category": "TRANSIENT_TRANSPORT", "status": "transport_failure", "requires_replay": True, "automatic_retry": False}
