#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
python -m compileall -q packages evaluations release
PYTHONPATH=packages python -m resurge_cli vectors conformance
PYTHONPATH=packages python -m resurge_cli e2e evidence/stage3/e2e-cases.json
python evaluations/release_gate.py
