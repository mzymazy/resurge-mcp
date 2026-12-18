"""Protocol-neutral core models for Resurge."""

ERROR_CATEGORIES = (
    "TOOL_UNAVAILABLE", "INVALID_ARGUMENT", "PERMISSION_DENIED", "TIMEOUT",
    "RATE_LIMITED", "TRANSIENT_TRANSPORT", "SEMANTIC_DRIFT",
    "DUPLICATE_OR_IDEMPOTENCY", "UNKNOWN",
)

ACTIONS = (
    "retry", "repair_argument", "refresh_schema", "query_existing_result",
    "switch_tool", "escalate", "stop",
)

DEFAULT_ACTIONS = {
    "TOOL_UNAVAILABLE": ("refresh_schema", 1),
    "INVALID_ARGUMENT": ("repair_argument", 1),
    "PERMISSION_DENIED": ("escalate", 0),
    "TIMEOUT": ("retry", 1),
    "RATE_LIMITED": ("retry", 1),
    "TRANSIENT_TRANSPORT": ("retry", 1),
    "SEMANTIC_DRIFT": ("refresh_schema", 0),
    "DUPLICATE_OR_IDEMPOTENCY": ("query_existing_result", 1),
    "UNKNOWN": ("stop", 0),
}


def validate_failure(event: dict) -> list[str]:
    required = ("event_id", "ts", "agent", "server_ref", "tool_ref",
                "raw_error_ref", "request_digest", "attempt_no", "idempotency")
    errors = [f"missing:{key}" for key in required if not event.get(key)]
    if event.get("idempotency") not in {"yes", "no", "unknown"}:
        errors.append("invalid:idempotency")
    if not isinstance(event.get("attempt_no"), int) or event.get("attempt_no", 0) < 1:
        errors.append("invalid:attempt_no")
    return errors


def recovery_plan(category: str, idempotency: str = "unknown", observed_effect: str = "none") -> dict:
    if category not in ERROR_CATEGORIES:
        category = "UNKNOWN"
    action, max_attempts = DEFAULT_ACTIONS[category]
    if category in {"TIMEOUT", "TRANSIENT_TRANSPORT"} and (idempotency != "yes" or observed_effect != "none"):
        action, max_attempts = "escalate", 0
    if category == "PERMISSION_DENIED":
        action = "escalate"
    return {
        "action": action,
        "preconditions": [f"category={category}"],
        "forbidden_actions": ["privilege_escalation"],
        "max_attempts": max_attempts,
        "stop_conditions": ["attempt_limit", "unknown_outcome"],
        "policy_version": "recovery-v0.1",
    }
