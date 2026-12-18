# Composite Failure Replay

## Purpose

Replay must preserve more than the final exception. A composite failure is an ordered set of layers produced during one call lifecycle.

## Record shape

Each record contains:

- `event_id`
- `call_layer`
- `transport_layer`
- `observed_effect`
- `policy_input`
- `policy_output`
- `replay_version`

## Replay invariants

1. The primary call category is not replaced by a shutdown error.
2. Unknown effect blocks automatic retry.
3. A partial failure cannot be replayed as success.
4. The same ordered layers produce the same policy decision.
5. Missing layers produce `UNKNOWN`, not an inferred category.

## Acceptance

A replay implementation must compare both layer order and policy output. Comparing only a final status is insufficient.
