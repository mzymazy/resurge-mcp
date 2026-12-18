# Adapter Lifecycle Model

Real SDK adapters expose two result layers.

1. **Call layer** records tool success or tool failure.
2. **Transport lifecycle layer** records startup, initialization, shutdown, and close failures.

A call timeout followed by `BrokenResourceError` is represented as `partial_failure` with two evidence layers. The shutdown error must not overwrite the original tool failure.
