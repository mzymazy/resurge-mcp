"""Optional subprocess boundary for MCP-like JSON request/response experiments."""
import json
import subprocess
from .adapter import ToolCall, ToolResult

class SubprocessAdapter:
    def __init__(self, command):
        self.command = command
        self.calls = []

    def call(self, request: ToolCall) -> ToolResult:
        self.calls.append(request)
        payload = {"method": "tools/call", "server_ref": request.server_ref, "tool_ref": request.tool_ref, "arguments": request.arguments}
        completed = subprocess.run(self.command, input=json.dumps(payload), text=True, capture_output=True, check=False)
        if completed.returncode != 0:
            return ToolResult(False, error={"code": "TRANSPORT_ERROR", "stderr_digest": completed.stderr[:200]}, observed_effect="unknown")
        response = json.loads(completed.stdout)
        if response.get("ok"):
            return ToolResult(True, value=response.get("value"), observed_effect=response.get("observed_effect", "unknown"))
        return ToolResult(False, error=response.get("error", {"code": "UNKNOWN"}), observed_effect=response.get("observed_effect", "unknown"))
