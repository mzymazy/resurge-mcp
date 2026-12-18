# RFC-0002: Recovery Policy

- Status: Draft
- Depends on: RFC-0001

## Purpose

Map a classified MCP failure to bounded, evidence-gated actions. Classification alone never authorizes execution.

## Policy rules

1. `PERMISSION_DENIED` cannot trigger privilege escalation.
2. `idempotency=unknown` blocks retries that may cause side effects.
3. `SEMANTIC_DRIFT` requires schema refresh before a new plan.
4. `UNKNOWN` permits only safe stop or human escalation.
5. Every automatic action has a maximum attempt count.
6. A successful recovery does not delete the original failure fact.

## Default action matrix

| Category | Default action | Max attempts | Escalation |
|---|---|---:|---|
| TOOL_UNAVAILABLE | refresh discovery | 1 | if still unavailable |
| INVALID_ARGUMENT | repair from schema | 1 | if repair ambiguous |
| PERMISSION_DENIED | stop | 0 | required |
| TIMEOUT | retry only if idempotent | 1 | unknown outcome |
| RATE_LIMITED | bounded backoff | 1 | missing retry window |
| TRANSIENT_TRANSPORT | reconnect and retry | 1 | possible side effect |
| SEMANTIC_DRIFT | refresh schema and pause | 0 | required |
| DUPLICATE_OR_IDEMPOTENCY | query existing result | 1 | result unavailable |
| UNKNOWN | stop | 0 | required |

## Required output

A recovery plan MUST include action, preconditions, forbidden actions, maximum attempts, stop conditions, policy version, and evidence references.
