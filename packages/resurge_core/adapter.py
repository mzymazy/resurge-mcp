"""Protocol-neutral adapter boundary. No MCP SDK dependency is required."""
from dataclasses import dataclass
from typing import Any, Protocol

@dataclass(frozen=True)
class ToolCall:
    server_ref: str
    tool_ref: str
    arguments: dict[str, Any]
    request_digest: str
    idempotency: str = "unknown"

@dataclass(frozen=True)
class ToolResult:
    ok: bool
    value: Any = None
    error: dict[str, Any] | None = None
    observed_effect: str = "unknown"

class ToolAdapter(Protocol):
    def discover(self) -> list[dict[str, Any]]: ...
    def call(self, request: ToolCall) -> ToolResult: ...
