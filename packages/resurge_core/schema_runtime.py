"""Dependency-free runtime checks for the Resurge schemas."""
from . import validate_failure, recovery_plan


def validate_failure_runtime(event: dict) -> dict:
    errors = validate_failure(event)
    return {"valid": not errors, "errors": errors, "schema": "failure-event-v0.1"}


def validate_recovery_runtime(plan: dict) -> dict:
    errors = []
    required = ("action", "preconditions", "forbidden_actions", "max_attempts", "stop_conditions", "policy_version")
    errors.extend(f"missing:{key}" for key in required if key not in plan)
    if plan.get("action") not in {"retry", "repair_argument", "refresh_schema", "query_existing_result", "switch_tool", "escalate", "stop"}:
        errors.append("invalid:action")
    if not isinstance(plan.get("max_attempts"), int) or plan.get("max_attempts", -1) < 0:
        errors.append("invalid:max_attempts")
    if not isinstance(plan.get("preconditions"), list):
        errors.append("invalid:preconditions")
    if plan.get("action") == "retry" and plan.get("max_attempts", 0) < 1:
        errors.append("unsafe:retry_without_attempt")
    return {"valid": not errors, "errors": errors, "schema": "recovery-plan-v0.1"}
