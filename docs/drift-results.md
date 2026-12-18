# Policy Drift Result Semantics

Policy drift uses three statuses:

- `allow`: policy and decision are unchanged.
- `safe_degradation`: policy changed but the new decision is escalation or stop.
- `unsafe_continuation`: policy changed while a retry-like action continues. This must be rejected and reviewed.

An unsafe continuation is a successful security detection, not a release-gate failure when it appears as an expected adversarial case.
