"""Normalize transport-neutral adapter failures into Resurge evidence."""
import hashlib
import json
from datetime import datetime, timezone


def digest(value: object) -> str:
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def normalize_failure(*, server_ref, tool_ref, agent, request, raw_error, transport="unknown", attempt_no=1, idempotency="unknown", observed_effect="unknown", ts=None):
    return {
        "event_id": digest({"server_ref": server_ref, "tool_ref": tool_ref, "request": request, "attempt": attempt_no}),
        "ts": ts or datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "agent": agent,
        "server_ref": server_ref,
        "tool_ref": tool_ref,
        "transport": transport,
        "raw_error_ref": digest(raw_error),
        "error_code": raw_error.get("code") if isinstance(raw_error, dict) else None,
        "error_text_digest": digest(raw_error),
        "request_digest": digest(request),
        "attempt_no": attempt_no,
        "idempotency": idempotency,
        "observed_effect": observed_effect,
    }
