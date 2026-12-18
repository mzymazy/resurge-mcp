# Versioning and Compatibility

## Facts

`coma-facts v0.1` minimum fields remain unchanged. Optional extensions are allowed only when consumers can ignore them safely.

## Policies

Unknown policy versions are blocked. They are never silently downgraded or migrated.

## Replay

A changed category, status, action, or retry decision requires review. A replay mismatch is evidence of policy drift, not an ordinary test failure.
