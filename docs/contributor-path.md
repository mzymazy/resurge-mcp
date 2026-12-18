# Contributor Path

## Fastest contribution

1. Add one failure fixture.
2. Add its expected category and safe action.
3. Add a conformance case.
4. Run the offline quality commands.
5. Explain any limitation in the evidence manifest.

## Adapter contribution

An adapter contributor implements `ToolAdapter`, preserves raw error and observed-effect data, and supplies discovery, success, permission, timeout, and transport fixtures. Adapter code must not implement retries.

## Review standard

A pull request must include a reproducible command, expected output, and a failure-mode note. Claims without evidence are rejected.
