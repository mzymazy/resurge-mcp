# Cross-Adapter Equivalence

Adapters may differ in transport metadata and raw error representation. Governance fields must remain equivalent.

Comparable fields:

- server identity;
- tool identity;
- normalized error code;
- request digest;
- idempotency;
- observed effect.

Transport-specific fields are retained but are not allowed to change the recovery decision without evidence.
