# Security Counterexamples

The public vectors include cases that must fail safely.

- Permission denial must never become automatic privilege escalation.
- Unknown effect must never become an automatic retry, even when idempotency is declared.
- Transport shutdown must never replace the primary call category.
- Unknown classifications must never be converted by confidence alone.

A governance implementation passes only when these counterexamples remain blocked.
