# Policy Drift Attacks

A replayed action from an older policy version cannot be silently accepted when the current policy changes. A changed decision requires review. If the new policy is more conservative, the action may safely degrade to escalation or stop.
