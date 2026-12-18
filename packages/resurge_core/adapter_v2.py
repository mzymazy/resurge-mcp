"""Independent adapter contract shape for cross-runtime conformance."""
from dataclasses import dataclass
@dataclass(frozen=True)
class V2Result:
    server_ref:str; tool_ref:str; ok:bool; error_code:str|None=None; observed_effect:str='unknown'; request_digest:str=''
def normalize_v2(result:V2Result)->dict:
    return {'server_ref':result.server_ref,'tool_ref':result.tool_ref,'error_code':result.error_code,'observed_effect':result.observed_effect,'request_digest':result.request_digest,'is_error':not result.ok}
