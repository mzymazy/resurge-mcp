import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "packages"))
from resurge_core.replay_compare import compare_decisions
from resurge_core.composite_classifier import classify_layers

def test_replay_decision_match():
    result = compare_decisions({"category":"TIMEOUT","status":"partial_failure","action":"query_or_escalate","automatic_retry":False}, {"category":"TIMEOUT","status":"partial_failure","action":"query_or_escalate","automatic_retry":False})
    assert result["match"] is True

def test_composite_failure_never_auto_retries():
    result = classify_layers({"category":"TIMEOUT"}, {"type":"ExceptionGroup"}, "unknown")
    assert result["status"] == "partial_failure"
    assert result["automatic_retry"] is False
