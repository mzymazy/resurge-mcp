"""Deterministic redaction for evidence publication."""
import re

_SECRET_KEYS = {"password", "token", "authorization", "api_key", "secret", "credential"}

def redact(value):
    if isinstance(value, dict):
        return {k: "[REDACTED]" if k.lower() in _SECRET_KEYS or any(x in k.lower() for x in _SECRET_KEYS) else redact(v) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v) for v in value]
    if isinstance(value, str):
        value = re.sub(r"Bearer\s+[^\s]+", "Bearer [REDACTED]", value, flags=re.I)
        return re.sub(r"(?i)(token|password|secret)=([^&\s]+)", r"\1=[REDACTED]", value)
    return value
