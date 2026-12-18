# Subprocess Adapter Experiment

`SubprocessAdapter` is an optional boundary for a local MCP-like process that reads one JSON request from stdin and returns one JSON response on stdout.

It is an experiment harness, not a claim of MCP protocol compatibility. A real MCP SDK adapter must map its own transport and tool result objects into the same `ToolCall` and `ToolResult` contract.
