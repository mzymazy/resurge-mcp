# Conformance Vector Runner

Run all public vectors:

`PYTHONPATH=packages python -m resurge_cli vectors conformance`

A vector runner returns non-zero if any required output differs. Adapter authors should map native SDK results into the vector input and preserve the required governance fields.
