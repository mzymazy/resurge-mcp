import argparse
import json
import sys
from pathlib import Path

from resurge_core import recovery_plan, validate_failure
from resurge_core.evaluator import evaluate_facts, evaluate_stage0, evaluate_policy_file, classification_report
from resurge_core.replay import replay_file
from resurge_core.schema_runtime import validate_failure_runtime, validate_recovery_runtime
from resurge_core.runner import run_cases
from resurge_core.normalize import normalize_failure
from resurge_core.conformance import run_directory
from resurge_core.adapter_report import compare_adapters


def main(argv=None):
    parser = argparse.ArgumentParser(prog="resurge")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate")
    validate.add_argument("input", type=Path)
    plan = sub.add_parser("plan")
    plan.add_argument("category")
    plan.add_argument("--idempotency", default="unknown", choices=["yes", "no", "unknown"])
    stage0 = sub.add_parser("stage0")
    stage0.add_argument("input", type=Path)
    facts = sub.add_parser("facts")
    facts.add_argument("input", type=Path)
    policy = sub.add_parser("policy")
    policy.add_argument("input", type=Path)
    replay = sub.add_parser("replay")
    replay.add_argument("input", type=Path)
    classify = sub.add_parser("classify")
    classify.add_argument("input", type=Path)
    check = sub.add_parser("check")
    check.add_argument("kind", choices=["failure", "plan"])
    check.add_argument("input", type=Path)
    e2e = sub.add_parser("e2e")
    e2e.add_argument("input", type=Path)
    normalize = sub.add_parser("normalize")
    normalize.add_argument("input", type=Path)
    vectors = sub.add_parser("vectors")
    vectors.add_argument("input", type=Path)
    args = parser.parse_args(argv)
    if args.command == "validate":
        errors = validate_failure(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps({"valid": not errors, "errors": errors}, indent=2))
        return 0 if not errors else 1
    if args.command == "plan":
        print(json.dumps(recovery_plan(args.category, args.idempotency), indent=2))
        return 0
    if args.command == "stage0":
        result = evaluate_stage0(args.input)
        print(json.dumps(result, indent=2))
        return 0 if all(x["valid"] for x in result["results"]) else 1
    if args.command == "facts":
        result = evaluate_facts(args.input)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["valid"] else 1
    if args.command == "policy":
        result = evaluate_policy_file(args.input)
        print(json.dumps(result, indent=2))
        return 0 if result["passed"] == result["total"] else 1
    if args.command == "replay":
        print(json.dumps(replay_file(args.input), indent=2))
        return 0
    if args.command == "classify":
        result = classification_report(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result, indent=2))
        return 0
    if args.command == "check":
        data = json.loads(args.input.read_text(encoding="utf-8"))
        result = validate_failure_runtime(data) if args.kind == "failure" else validate_recovery_runtime(data)
        print(json.dumps(result, indent=2))
        return 0 if result["valid"] else 1
    if args.command == "e2e":
        result = run_cases(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result, indent=2))
        return 0
    if args.command == "normalize":
        data = json.loads(args.input.read_text(encoding="utf-8"))
        result = normalize_failure(**data)
        print(json.dumps(result, indent=2))
        return 0
    if args.command == "vectors":
        result = run_directory(args.input)
        print(json.dumps(result, indent=2))
        return 0 if result["passed"] == result["total"] else 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
