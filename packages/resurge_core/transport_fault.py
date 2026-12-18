from .session_safety import after_timeout, after_cancellation

def classify_transport_fault(error_type: str, call_category: str | None = None) -> dict:
    if error_type in {'TimeoutError','McpError'}:
        base=after_timeout()
    elif error_type in {'CancelledError','ExceptionGroup'}:
        base=after_cancellation()
    else:
        base={'state':'unknown','allow_new_call':False,'action':'escalate','reason':'unrecognized lifecycle fault'}
    base.update({'call_category':call_category,'requires_replay':True,'automatic_retry':False})
    return base
