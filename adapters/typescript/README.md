# TypeScript Adapter Template

This directory defines the expected mapping for a TypeScript MCP client. It intentionally contains no SDK-specific dependency.

An implementation must map:

- tool discovery to `server_ref`, `tool_ref`, and `schema_digest`;
- one call request to `ToolCall`;
- one response or failure to `ToolResult`;
- raw error and observed effect to the normalization boundary.

It must not implement retry policy. Resurge Core owns recovery decisions.
