# Transport Recovery Policy

Transport shutdown errors are recorded separately from tool-call errors.

- If the call failed and shutdown also failed, result status is `partial_failure`.
- The original call category remains authoritative for tool policy.
- The shutdown error blocks declaring the experiment complete.
- Replay must preserve both layers.
- No automatic retry is authorized solely because shutdown failed.
- If observed effect is unknown, partial, or committed, the action is query-or-escalate.
