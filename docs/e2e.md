# End-to-End Offline Run

The fake adapter provides deterministic tool discovery and scripted failures without a network or MCP server.

Run:

`PYTHONPATH=packages python -m resurge_cli e2e evidence/stage3/e2e-cases.json`

The run verifies that adapter output is passed through policy evaluation and produces a bounded outcome. It is a conformance harness, not evidence of real MCP compatibility.
