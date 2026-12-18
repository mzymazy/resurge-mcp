# Identity and Replay Safety

Resurge treats identity, policy version, and stored facts as separate inputs.

- Unverified agent identity is rejected.
- Old policy actions are not replayed under a newer policy without review.
- Facts are evidence, not executable instructions.
- An append-only record cannot authorize a new action by itself.
