"""Conservative classification of normalized real adapter errors."""

def classify_error(*, error_code=None, error_text="", observed_effect="unknown", transport_error=False):
    code=(error_code or "").upper(); text=(error_text or "").lower()
    if transport_error:
        return "TRANSIENT_TRANSPORT" if not error_code else code
    if code in {"PERMISSION_DENIED", "FORBIDDEN", "UNAUTHORIZED"} or "permission" in text or "authoriz" in text:
        return "PERMISSION_DENIED"
    if code in {"TIMEOUT", "DEADLINE_EXCEEDED"} or "timeout" in text:
        return "TIMEOUT"
    if code in {"INVALID_ARGUMENT", "VALIDATION_ERROR"}:
        return "INVALID_ARGUMENT"
    return "UNKNOWN"
