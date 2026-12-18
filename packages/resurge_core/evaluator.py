"""Deterministic offline evaluators for the first conformance stages."""
import json
from pathlib import Path
from . import recovery_plan, validate_failure
from .facts import validate_fact


def evaluate_stage0(directory: str | Path) -> dict:
    root = Path(directory)
    results = []
    for path in sorted(root.rglob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        errors = validate_failure(data)
        results.append({"file": str(path), "valid": not errors, "errors": errors})
    return {"stage": "stage0", "total": len(results), "results": results}


def evaluate_facts(path: str | Path) -> dict:
    results = []
    for line_no, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        fact = json.loads(line)
        errors = validate_fact(fact)
        results.append({"line": line_no, "valid": not errors, "errors": errors})
    return {"total": len(results), "valid": all(x["valid"] for x in results), "results": results}


def evaluate_policy(cases: list[dict]) -> dict:
    results = []
    for case in cases:
        plan = recovery_plan(case["category"], case.get("idempotency", "unknown"))
        results.append({"name": case["name"], "pass": all(plan.get(k) == v for k, v in case.get("expected", {}).items()), "plan": plan})
    return {"total": len(results), "passed": sum(x["pass"] for x in results), "results": results}


def evaluate_policy_file(path: str | Path) -> dict:
    cases = json.loads(Path(path).read_text(encoding="utf-8"))
    return evaluate_policy(cases)


def classification_report(records: list[dict]) -> dict:
    labels = sorted({r.get("expected") for r in records} | {r.get("predicted") for r in records})
    matrix = {actual: {pred: 0 for pred in labels} for actual in labels}
    for record in records:
        matrix[record["expected"]][record["predicted"]] += 1
    correct = sum(matrix[label][label] for label in labels)
    total = len(records)
    per_label = {}
    for label in labels:
        tp = matrix[label][label]
        fp = sum(matrix[actual][label] for actual in labels if actual != label)
        fn = sum(matrix[label][pred] for pred in labels if pred != label)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        per_label[label] = {"precision": precision, "recall": recall}
    macro_f1 = 0.0
    for label in labels:
        p, r = per_label[label]["precision"], per_label[label]["recall"]
        macro_f1 += (2 * p * r / (p + r)) if p + r else 0.0
    return {"total": total, "accuracy": correct / total if total else 0.0, "macro_f1": macro_f1 / len(labels) if labels else 0.0, "labels": labels, "confusion_matrix": matrix, "per_label": per_label}
