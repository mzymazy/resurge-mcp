# Streamable HTTP Experiment

## Objective

Run the same Resurge governance cases through a streamable HTTP MCP transport and compare normalized governance fields with the stdio baseline.

## Required cases

1. Tool discovery.
2. Successful call.
3. Permission failure.
4. Timeout.
5. Transport disconnect.

## Acceptance

The transport may produce different raw metadata. It must preserve the same server identity, tool identity, error meaning, request digest, idempotency, and observed-effect state.

## Current status

The comparison harness is ready. A live HTTP server run remains a separate experiment because network lifecycle and server startup must be recorded as evidence rather than inferred from stdio behavior.
