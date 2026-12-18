# Adapter Contract

Resurge core does not depend on a specific MCP SDK. An adapter translates a protocol's discovery and call results into `ToolCall` and `ToolResult`.

## Required operations

- `discover()` returns tool identity, schema digest, and capability metadata.
- `call(request)` returns either a successful value or a structured error with observed-effect state.

## Safety boundary

The adapter MUST preserve raw error references, request digests, idempotency state, and observed side effects. It MUST NOT silently retry. Recovery policy belongs to Resurge core.

## Initial implementations

The first adapter target is intentionally deferred until the protocol-neutral contract is stable. This avoids coupling the core to one SDK.
