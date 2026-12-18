# Public Development Acceptance

## Verified

- Real Python MCP SDK stdio discovery and call execution.
- Real Python MCP SDK streamable HTTP discovery and call execution.
- Cross-transport permission normalization.
- Cross-transport timeout and disconnect normalization in the protocol-neutral harness.
- Public conformance vectors 3/3.
- Offline replay digest.
- CI quality workflow.

## Remaining boundary

The dual-transport timeout and disconnect cases currently use protocol-neutral normalized fixtures. Live timeout/disconnect behavior must be collected per SDK and transport because lifecycle failures vary by implementation.

## Status

Public development preview. No production compatibility or universal reliability claim.
