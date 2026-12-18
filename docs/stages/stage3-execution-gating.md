# Stage 3: Execution Gating

## Claim
Recovery actions are executable only when their preconditions are satisfied.

## Evidence
`evidence/stage3/` contains gate, side-effect, idempotency, and escalation cases.

## Reproduction
`python -m resurge_cli evaluate gating --input evidence/stage3`

## Pass criteria
L4 actions are denied by default. Unknown outcome stops automation. A single authorization cannot be reused for another action.
