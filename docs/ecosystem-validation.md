# Ecosystem Validation Protocol

Each real implementation contributes one case bundle per scenario:

- discovery;
- success;
- invalid argument;
- permission denial;
- timeout;
- transport failure;
- partial or unknown effect when observable.

Each bundle records SDK, version, transport, tool identity, request digest, raw result reference, normalized event, expected policy, replay command, and limitations. Credentials and private arguments are excluded.
