# Resurge Release Candidate Assessment

## Candidate scope

The candidate covers protocol-neutral failure semantics, bounded recovery, lifecycle-aware transport failures, append-only facts, replay, public conformance vectors, and real Python MCP SDK evidence for stdio and streamable HTTP.

## One-command replay

```text
./replay.sh
```

## Candidate decision

The candidate is technically ready for external review and adapter contributions. It remains a development preview until an independent party runs `replay.sh`, real adapter evidence is reproduced, and the security review is complete.

## No overclaim

This candidate does not claim universal MCP compatibility, complete autonomous recovery, or production performance improvement.
