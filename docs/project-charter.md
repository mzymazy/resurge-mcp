# Resurge Project Charter

Resurge provides a shared failure language and deterministic recovery governance layer for MCP tool calls.

The first release defines failure events, classifications, recovery policies, execution gates, evidence records, and offline replay. It is not an MCP server marketplace, general agent planner, authorization issuer, or unlimited retry system.

Principles: evidence before action, unknown is valid, bounded recovery, no implicit privilege escalation, append-only facts, reproducible releases, and public negative results.

The six-field `coma-facts v0.1` minimum set remains `ts`, `agent`, `key`, `value`, `status`, `source`.
