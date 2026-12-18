import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "packages"))
from resurge_core import recovery_plan, validate_failure


def test_valid_fixture_contract():
    event = {
        "event_id": "x", "ts": "2026-12-17T00:00:00Z", "agent": "a",
        "server_ref": "s", "tool_ref": "t", "raw_error_ref": "r",
        "request_digest": "d", "attempt_no": 1, "idempotency": "yes",
    }
    assert validate_failure(event) == []


def test_permission_denied_escalates_without_retry():
    plan = recovery_plan("PERMISSION_DENIED", "yes")
    assert plan["action"] == "escalate"
    assert plan["max_attempts"] == 0


def test_unknown_idempotency_blocks_timeout_retry():
    plan = recovery_plan("TIMEOUT", "unknown")
    assert plan["action"] == "escalate"
    assert plan["max_attempts"] == 0
