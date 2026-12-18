import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "packages"))
from resurge_core.normalize import normalize_failure
from resurge_core.redact import redact
from resurge_core.schema_runtime import validate_failure_runtime


def test_normalized_event_passes_contract():
    event = normalize_failure(server_ref="s", tool_ref="t", agent="a", request={"x": 1}, raw_error={"code": "TIMEOUT"})
    assert validate_failure_runtime(event)["valid"]


def test_redaction_removes_secret_keys():
    value = redact({"token": "secret-value", "nested": {"password": "pw"}, "message": "Bearer abc"})
    assert value["token"] == "[REDACTED]"
    assert value["nested"]["password"] == "[REDACTED]"
    assert "abc" not in value["message"]
