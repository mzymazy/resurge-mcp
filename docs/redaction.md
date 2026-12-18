# Evidence Redaction

Before evidence leaves the local execution boundary, sensitive keys such as token, password, authorization, secret, credential, and api_key are replaced with `[REDACTED]`.

Redaction is conservative and deterministic. It does not prove that all sensitive data has been removed. The current limitation is documented and requires a security review before public production use.
