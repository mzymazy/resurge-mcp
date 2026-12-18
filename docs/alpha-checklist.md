# Alpha-0.1 Checklist

## Protocol

- [x] RFC-0001 failure semantics draft
- [x] RFC-0002 recovery policy draft
- [x] coma-facts v0.1 minimum fields preserved
- [x] UNKNOWN safety rule documented

## Evaluation

- [x] Stage 0 input evaluator
- [x] Stage 1 classification report
- [x] Stage 2 policy evaluator
- [x] Stage 4 replay digest
- [ ] Real MCP failure corpus
- [ ] Cross-implementation comparison
- [ ] Independent third-party replay

## Engineering

- [x] Python CLI skeleton
- [x] JSON schemas
- [x] Append-only facts writer
- [x] Deterministic policy output
- [ ] Runtime JSON Schema validation
- [ ] MCP adapter
- [ ] Automated test dependency

## Release rule

Do not label the project `v0.1.0` until the unchecked evaluation and engineering items have evidence. The current target is an internal `alpha-0.1` design checkpoint.
