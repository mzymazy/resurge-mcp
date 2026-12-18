# Stage 0: Input Contract

## Claim
A failure event can be represented without losing identity, provenance, or replay references.

## Evidence
`evidence/stage0/` contains valid, invalid, and redaction fixtures.

## Reproduction
`python -m resurge_cli conformance stage0 --input evidence/stage0`

## Pass criteria
Missing identity, timestamp, tool reference, or raw evidence reference fails validation. Unknown error content remains representable.

## Limits
This stage does not prove that the observed error is truthful.
