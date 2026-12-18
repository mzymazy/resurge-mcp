"""Offline end-to-end runner for adapter, policy, facts, and replay."""
from .adapter import ToolCall, ToolResult
from .fake_adapter import FakeAdapter
from . import recovery_plan


def run_case(case: dict) -> dict:
    adapter = FakeAdapter(scripted=[ToolResult(ok=False, error=case.get("error", {}), observed_effect=case.get("observed_effect", "unknown"))])
    request = ToolCall("fake", case.get("tool_ref", "echo"), case.get("arguments", {}), case.get("request_digest", "req"), case.get("idempotency", "unknown"))
    first = adapter.call(request)
    plan = recovery_plan(case["category"], request.idempotency)
    if not first.ok and plan["action"] == "retry" and plan["max_attempts"] > 0:
        second = adapter.call(request)
        outcome = "recovered" if second.ok else "failed_safe"
    elif first.ok:
        outcome = "succeeded"
    else:
        outcome = "escalate" if plan["action"] == "escalate" else "failed_safe"
    return {"name": case["name"], "category": case["category"], "action": plan["action"], "attempts": len(adapter.calls), "outcome": outcome, "expected_outcome": case.get("expected_outcome")}


def run_cases(cases: list[dict]) -> dict:
    results = [run_case(case) for case in cases]
    return {"total": len(results), "results": results, "passed": sum(r["outcome"] == r.get("expected_outcome", r["outcome"]) for r in results)}
