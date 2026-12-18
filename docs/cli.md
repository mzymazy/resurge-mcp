# CLI Contract

```text
PYTHONPATH=packages python -m resurge_cli validate fixtures/valid/invalid-argument.json
PYTHONPATH=packages python -m resurge_cli plan TIMEOUT --idempotency unknown
PYTHONPATH=packages python -m resurge_cli stage0 fixtures/valid
PYTHONPATH=packages python -m resurge_cli facts evidence/sample-facts.jsonl
PYTHONPATH=packages python -m resurge_cli policy evidence/stage2/policy-cases.json
PYTHONPATH=packages python -m resurge_cli replay evidence/sample-facts.jsonl
```
PYTHONPATH=packages python -m resurge_cli check failure fixtures/valid/invalid-argument.json
PYTHONPATH=packages python -m resurge_cli check plan evidence/stage2/example-plan.json
PYTHONPATH=packages python -m resurge_cli e2e evidence/stage3/e2e-cases.json
