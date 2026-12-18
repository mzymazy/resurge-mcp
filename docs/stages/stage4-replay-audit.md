# Stage 4: Replay

## Claim
A third party can replay the same JSONL evidence and obtain a stable digest.

## Reproduction
`python -m resurge_cli replay evidence/sample-facts.jsonl`

## Pass criteria
The same file produces the same record count and SHA-256 digest. Changes to any canonical record change the digest.
