# HTTP Timeout Recovery

A streamable HTTP timeout is treated as a session safety event, not as an ordinary retryable tool error.

Observed sequence:

```text
McpError timeout → CancelledError → transport shutdown exception
```

Required policy:

- stop calls on the current session;
- preserve all layers;
- close the session;
- recreate only under an explicit bounded policy;
- never retry the original side-effecting request automatically.
