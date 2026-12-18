"""Lifecycle states for real adapter experiments."""
from enum import Enum

class Lifecycle(str, Enum):
    CREATED = "created"
    STARTED = "started"
    INITIALIZED = "initialized"
    CALLING = "calling"
    CALL_FAILED = "call_failed"
    CALL_SUCCEEDED = "call_succeeded"
    SHUTDOWN_FAILED = "shutdown_failed"
    CLOSED = "closed"

_ALLOWED = {
    Lifecycle.CREATED: {Lifecycle.STARTED},
    Lifecycle.STARTED: {Lifecycle.INITIALIZED, Lifecycle.SHUTDOWN_FAILED},
    Lifecycle.INITIALIZED: {Lifecycle.CALLING, Lifecycle.SHUTDOWN_FAILED},
    Lifecycle.CALLING: {Lifecycle.CALL_FAILED, Lifecycle.CALL_SUCCEEDED, Lifecycle.SHUTDOWN_FAILED},
    Lifecycle.CALL_FAILED: {Lifecycle.CALLING, Lifecycle.SHUTDOWN_FAILED, Lifecycle.CLOSED},
    Lifecycle.CALL_SUCCEEDED: {Lifecycle.CALLING, Lifecycle.SHUTDOWN_FAILED, Lifecycle.CLOSED},
    Lifecycle.SHUTDOWN_FAILED: {Lifecycle.CLOSED},
    Lifecycle.CLOSED: set(),
}

def transition(current: Lifecycle, target: Lifecycle) -> Lifecycle:
    if target not in _ALLOWED[current]:
        raise ValueError(f"invalid lifecycle transition: {current.value}->{target.value}")
    return target
