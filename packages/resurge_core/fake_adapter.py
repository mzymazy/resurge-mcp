"""Deterministic adapter used for offline conformance and replay."""
from .adapter import ToolCall, ToolResult

class FakeAdapter:
    def __init__(self, tools=None, scripted=None):
        self.tools = tools or [{"server_ref": "fake", "tool_ref": "echo", "schema_digest": "sha256:echo-v1"}]
        self.scripted = list(scripted or [])
        self.calls = []

    def discover(self):
        return self.tools

    def call(self, request: ToolCall) -> ToolResult:
        self.calls.append(request)
        if self.scripted:
            result = self.scripted.pop(0)
            return result
        return ToolResult(ok=True, value={"echo": request.arguments}, observed_effect="none")
