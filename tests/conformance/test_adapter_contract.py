import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2] / "packages"))
from resurge_core.adapter import ToolCall
from resurge_core.fake_adapter import FakeAdapter


def test_discovery_has_identity_and_schema():
    tools = FakeAdapter().discover()
    assert tools and all("server_ref" in t and "tool_ref" in t and "schema_digest" in t for t in tools)


def test_adapter_does_not_retry():
    adapter = FakeAdapter()
    result = adapter.call(ToolCall("fake", "echo", {"x": 1}, "req-1", "unknown"))
    assert result.ok is True
    assert len(adapter.calls) == 1


def test_adapter_preserves_observed_effect():
    from resurge_core.adapter import ToolResult
    adapter = FakeAdapter(scripted=[ToolResult(False, error={"code": "timeout"}, observed_effect="unknown")])
    result = adapter.call(ToolCall("fake", "echo", {}, "req-2", "unknown"))
    assert result.observed_effect == "unknown"
