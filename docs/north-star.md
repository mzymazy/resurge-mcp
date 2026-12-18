# Resurge North Star

## Ultimate goal

Resurge is a protocol-neutral governance infrastructure that gives MCP and agent tool calls a shared failure language, bounded recovery decisions, and independently replayable evidence.

## The irreducible loop

1. Observe a failure without losing raw evidence.
2. Classify it conservatively.
3. Select a bounded and permission-safe action.
4. Separate business failure from transport failure.
5. Append facts without rewriting history.
6. Replay the decision independently.
7. Publish limitations and negative results.

## Anti-drift rules

Resurge must not become:

- a general MCP client;
- a server marketplace;
- an agent planner;
- a generic observability dashboard;
- a permission issuer;
- an audit-chain product whose main novelty is storage.

Every feature must improve classification, safe recovery, evidence integrity, or replayability. Otherwise it belongs outside the core project.
