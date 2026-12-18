# RFC-0001: Resurge Failure Semantics

- Status: Draft
- Scope: MCP tool-call failures
- Compatibility: coma-facts v0.1

This RFC defines a machine-readable failure event and classification model. It requires explicit evidence, preserves `UNKNOWN` as a valid result, and separates classification from recovery authorization.

A classifier MUST return `UNKNOWN` when evidence is insufficient, mutually conflicting, unable to establish side effects, or unable to associate the error with the current call.

A classification MUST reference the original error, request digest, server identity, tool identity, agent identity, attempt count, idempotency state, and classifier version.

Implementations MUST preserve `ts`, `agent`, `key`, `value`, `status`, and `source`. Optional `id`, `supersedes`, and `ttl` MUST NOT become required.

Permission failures MUST NOT cause automatic privilege escalation. Unknown idempotency MUST block unsafe retries. Sensitive values MUST be redacted before publication.
