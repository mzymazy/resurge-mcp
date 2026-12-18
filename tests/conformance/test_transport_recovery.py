import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "packages"))
from resurge_core.transport_recovery import transport_decision
from resurge_core.composite import classify_composite

def test_unknown_effect_never_retries_after_shutdown_error():
    result = transport_decision(call_status="call_failed", shutdown_error="ExceptionGroup", observed_effect="unknown")
    assert result["automatic_retry"] is False
    assert result["action"] == "query_or_escalate"

def test_call_category_survives_transport_failure():
    result = classify_composite(call_category="TIMEOUT", transport_error="ExceptionGroup")
    assert result["category"] == "TIMEOUT"
    assert result["secondary_layer"] == "transport_shutdown"
    assert result["requires_replay"] is True
