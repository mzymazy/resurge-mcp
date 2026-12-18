# Real Python MCP SDK Compatibility Report

## Environment

- SDK: `mcp`
- Version: `1.29.0`
- Transport: stdio
- Server: local fixture server
- Date: 2026-12-17

## Observed cases

| Case | Result | Resurge handling |
|---|---|---|
| Discovery | Passed | Tool list recorded with names |
| Success | Passed | Result preserved |
| Permission failure | Observed | Normalized as call-layer failure |
| Timeout | Observed | Normalized with unknown effect |
| Shutdown after timeout | Failed at transport close | Recorded as second transport layer |

## Decision

The adapter boundary is viable for the observed SDK version. The experiment is **partial**, because the timeout path triggers a transport shutdown exception. This is retained as evidence and is not counted as full compatibility.

## Required follow-up

- Add explicit transport-close recovery handling.
- Repeat with a clean environment.
- Compare one alternate transport.
- Run the same normalized evidence through offline replay.
