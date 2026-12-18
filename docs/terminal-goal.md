# Terminal Goal

Resurge reaches its terminal engineering goal when an agent tool call can be handled consistently across implementations:

1. observe raw failure evidence;
2. normalize it without losing identity or effect state;
3. classify conservatively;
4. stop unsafe continuation;
5. recreate a broken session only under policy;
6. retry only when idempotency and effect evidence permit;
7. otherwise query or escalate;
8. append facts and replay the decision independently.

The project is complete as a governance substrate when this loop is conformance-tested across multiple SDKs and transports. Additional features are outside the terminal core unless they strengthen this loop.
