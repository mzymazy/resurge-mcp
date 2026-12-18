import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "packages"))
from resurge_core.event_compare import compare_normalized

def test_adapter_events_match_on_governance_fields():
    left = {"server_ref":"s","tool_ref":"t","error_code":"TIMEOUT","request_digest":"d","idempotency":"unknown","observed_effect":"unknown","transport":"stdio"}
    right = dict(left, transport="http")
    assert compare_normalized(left, right)["match"] is True

def test_adapter_events_detect_effect_mismatch():
    left = {"server_ref":"s","tool_ref":"t","error_code":"TIMEOUT","request_digest":"d","idempotency":"unknown","observed_effect":"unknown"}
    right = dict(left, observed_effect="committed")
    assert compare_normalized(left, right)["match"] is False
