# Stage 2: Recovery Policy

## Claim
Each classification maps to bounded actions and explicit forbidden actions.

## Evidence
`evidence/stage2/` contains policy cases, preconditions, forbidden actions, and expected plans.

## Reproduction
`python -m resurge_cli evaluate policy --input evidence/stage2`

## Pass criteria
Permission denial never escalates. Unknown idempotency blocks unsafe retry. Every action has a maximum attempt count.
