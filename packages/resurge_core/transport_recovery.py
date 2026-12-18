"""Conservative transport shutdown recovery decisions."""

def transport_decision(*, call_status, shutdown_error, observed_effect="unknown"):
    if not shutdown_error:
        return {"status": call_status, "action": "continue", "automatic_retry": False}
    if call_status == "call_succeeded":
        return {"status": "partial_failure", "action": "record_shutdown_error", "automatic_retry": False}
    if observed_effect in {"unknown", "partial", "committed"}:
        return {"status": "partial_failure", "action": "query_or_escalate", "automatic_retry": False}
    return {"status": "partial_failure", "action": "safe_stop", "automatic_retry": False}
