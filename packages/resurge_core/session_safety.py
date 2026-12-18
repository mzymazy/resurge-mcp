"""Safe session state after timeout and cancellation."""
from enum import Enum
class SessionState(str, Enum):
    READY='ready'; CALLING='calling'; TIMEOUT='timeout'; CANCELLED='cancelled'; CLOSED='closed'; UNKNOWN='unknown'

def after_timeout() -> dict:
    return {'state':SessionState.TIMEOUT.value,'allow_new_call':False,'action':'close_and_recreate','reason':'session state may be cancelled'}

def after_cancellation() -> dict:
    return {'state':SessionState.CANCELLED.value,'allow_new_call':False,'action':'close_and_recreate','reason':'transport cancellation invalidates safe continuation'}
