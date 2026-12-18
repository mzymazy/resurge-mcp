# Real Adapter Experiment Plan

## Purpose

Test whether the protocol-neutral adapter contract can wrap one real MCP client without changing Resurge core semantics.

## Required observations

- Tool discovery identity and schema digest.
- Raw tool error reference.
- Request digest.
- Idempotency state.
- Observed effect state.
- Transport and protocol metadata.

## Acceptance criteria

1. The adapter performs exactly one call unless Resurge policy authorizes another.
2. A permission error remains `PERMISSION_DENIED`.
3. An ambiguous timeout remains `UNKNOWN` or `TIMEOUT` only with evidence.
4. The same replay fixture produces the same normalized event.
5. No real credential or sensitive argument enters evidence fixtures.

## Dependency policy

The real SDK is an optional development dependency. Core and fake conformance remain runnable without it.
