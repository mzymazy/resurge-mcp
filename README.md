# Resurge

> ## ⚠️ Pre-Ecosystem Development Preview — `0.1.0-rc1`
>
> This repository is **NOT production-ready**. It is published to invite feedback on
> the protocol, adapters, and replay reproducibility. Explicit limitations:
>
> - **Not production-ready.** No guarantee of performance or safety in deployment.
> - **Not universally MCP-compatible.** Real SDK evidence is limited to `mcp 1.29.0`
>   (stdio and streamable HTTP; a partial failure on lifecycle shutdown is recorded
>   as evidence, not hidden).
> - **Independent replay is pending.** The replay bundle passes locally; no
>   third-party result has been submitted.
> - **External security review is pending.** An internal checklist and adversarial
>   tests exist, but there is no external sign-off.
> - **Hosted CI evidence is pending.** A workflow and local equivalent exist; no
>   hosted CI run artifact is present.
> - **Second real SDK validation is pending.** Only an independent contract fixture
>   exists, not a second SDK implementation.
>
> Do **not** treat this as `v0.1.0` or production ready. See
> [`release/delivery-index.json`](release/delivery-index.json) and
> [`RELEASE_CHECKLIST.md`](RELEASE_CHECKLIST.md) for the live blocker status.

## Deterministic failure semantics and safe recovery for MCP

Resurge is an open governance layer that turns MCP tool failures into machine-readable semantics, bounded recovery plans, safe execution decisions, append-only evidence, and reproducible replay results.

Initial categories: `TOOL_UNAVAILABLE`, `INVALID_ARGUMENT`, `PERMISSION_DENIED`, `TIMEOUT`, `RATE_LIMITED`, `TRANSIENT_TRANSPORT`, `SEMANTIC_DRIFT`, `DUPLICATE_OR_IDEMPOTENCY`, `UNKNOWN`.

Design commitments: `UNKNOWN` is valid, permission failures never trigger implicit privilege escalation, unknown idempotency blocks unsafe retries, facts are append-only, and published claims require reproducible evidence.

Status: protocol and evaluation design phase.

Specification: CC-BY-4.0. Code: Apache-2.0.
