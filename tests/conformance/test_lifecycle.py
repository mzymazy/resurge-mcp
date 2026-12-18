import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "packages"))
from resurge_core.lifecycle import Lifecycle, transition
from resurge_core.error_layers import classify_layer

def test_call_and_shutdown_layers_are_separate():
    result = classify_layer(call_error={"code":"TIMEOUT"}, shutdown_error={"type":"BrokenResourceError"})
    assert result["status"] == "partial_failure"
    assert [x["layer"] for x in result["layers"]] == ["call", "transport_shutdown"]

def test_valid_lifecycle_path():
    state = transition(Lifecycle.CREATED, Lifecycle.STARTED)
    state = transition(state, Lifecycle.INITIALIZED)
    state = transition(state, Lifecycle.CALLING)
    state = transition(state, Lifecycle.CALL_FAILED)
    state = transition(state, Lifecycle.SHUTDOWN_FAILED)
    assert transition(state, Lifecycle.CLOSED) == Lifecycle.CLOSED
