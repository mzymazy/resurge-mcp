from .error_classifier import classify_error

def normalize_transport_result(*, transport, server_ref, tool_ref, request_digest, result):
    error=result.get('error') or {}
    category=classify_error(error_code=error.get('code'), error_text=error.get('message', result.get('content','')), observed_effect=result.get('observed_effect','unknown'), transport_error=result.get('transport_error',False))
    return {'transport':transport,'server_ref':server_ref,'tool_ref':tool_ref,'request_digest':request_digest,'error_code':error.get('code'),'category':category,'observed_effect':result.get('observed_effect','unknown'),'is_error':bool(result.get('is_error',not result.get('ok',False)))}
