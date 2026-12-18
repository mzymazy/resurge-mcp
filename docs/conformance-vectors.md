# Public Conformance Vectors

The `conformance/` directory contains small, protocol-neutral vectors. Adapter authors must map their native errors into the vector inputs and obtain the required outputs.

A vector is accepted only when the adapter preserves identity, error meaning, idempotency, observed effect, and composite-layer state.
