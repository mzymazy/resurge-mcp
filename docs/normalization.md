# Failure Normalization

Adapters preserve raw evidence and call `normalize_failure` before policy evaluation. Normalization does not classify the failure. It only creates a stable, redacted event with identity, digests, transport metadata, idempotency, and observed-effect state.

The timestamp in deterministic fixtures is fixed. Production adapters must provide the observed timestamp.
