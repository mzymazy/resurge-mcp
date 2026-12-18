#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
export PYTHONPATH="$ROOT/packages"
python -m resurge_cli check failure "$ROOT/fixtures/valid/invalid-argument.json"
python -m resurge_cli policy "$ROOT/evidence/stage2/policy-cases.json"
python -m resurge_cli vectors "$ROOT/conformance"
python -m resurge_cli e2e "$ROOT/evidence/stage3/e2e-cases.json"
python -m resurge_cli replay "$ROOT/evidence/sample-facts.jsonl"
python "$ROOT/evaluations/cross-adapter-report.py"
python "$ROOT/evaluations/dual-transport-cases.py"
