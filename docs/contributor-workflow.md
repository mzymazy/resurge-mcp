# Contributor Workflow

## Add a new failure class

1. Write an RFC.
2. Add positive and adjacent negative fixtures.
3. Add a conformance vector.
4. Define safe and forbidden actions.
5. Add a replay example.
6. Update the limitation report.

## Add an adapter

1. Implement the adapter contract.
2. Preserve raw error and observed-effect evidence.
3. Run all public vectors.
4. Produce a normalized evidence file.
5. Run `./replay.sh`.
6. Include a report of unsupported cases.

## Review rule

A change that cannot be independently replayed is incomplete.
