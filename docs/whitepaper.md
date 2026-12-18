# Resurge: A Governance Layer for the Agent Tool-Calling Era

## Abstract

AI systems increasingly depend on external tools. The difficult failure is not only that a tool returns an error. The system must determine what failed, whether an external effect occurred, what may be attempted safely, and how another party can independently verify the decision.

Resurge defines a protocol-neutral governance layer for MCP and related agent tool calls. It combines structured failure semantics, bounded recovery policy, lifecycle-aware execution gates, append-only facts, and deterministic replay.

## The central problem

Natural-language errors are insufficient for safe autonomous recovery. A timeout may mean that the server never received a request, completed it without returning, or committed a side effect before the connection failed. These states require different actions.

## The Resurge model

```text
observe → normalize → classify → constrain → execute → evaluate → append → replay
```

The model deliberately separates observation from authorization. A classifier may propose a category, but a policy gate decides whether any action is allowed.

## Design contribution

Resurge's contribution is the combination of:

- machine-readable failure categories;
- explicit `UNKNOWN` and `partial_failure` states;
- bounded recovery actions;
- transport and business failure separation;
- append-only coma-facts compatibility;
- replayable evidence and public negative results.

The project does not claim that signatures or audit chains alone solve MCP governance. Those are supporting mechanisms. The primary object of governance is the recovery decision.

## Safety boundary

Permission denial never causes implicit privilege escalation. Unknown idempotency blocks unsafe retries. Unknown side effects require query-or-escalate. A shutdown exception cannot erase the original call failure.

## Evaluation discipline

Every capability requires a fixture, a command, an expected output, and a limitation statement. Fixture metrics are not production performance. Real compatibility claims require an SDK-specific experiment and independent replay.

## Current status

Resurge has an internal alpha implementation with offline evaluators, fake and subprocess adapters, a real Python MCP SDK experiment, lifecycle-aware failure evidence, and CI quality gates. The real SDK experiment currently records a partial failure during stdio shutdown and treats that result as evidence.

## Long-term outcome

The intended outcome is a shared governance substrate that allows different agents, clients, SDKs, and tool servers to handle failure with consistent semantics and independently verifiable safety boundaries.
