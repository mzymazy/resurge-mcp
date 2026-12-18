from .adapter_v2 import V2Result, normalize_v2
from .conformance import run_directory

def run_adapter_case(adapter_name, result):
    normalized=normalize_v2(result)
    return {'adapter':adapter_name,'normalized':normalized,'valid':bool(normalized['server_ref'] and normalized['tool_ref'] and normalized['request_digest'])}

def terminal_adapter_report(vector_dir):
    vectors=run_directory(vector_dir)
    cases=[run_adapter_case('adapter-v2',V2Result('server-v2','timeout_probe',False,'TIMEOUT','unknown','sha256:req'))]
    return {'vectors':vectors,'adapter_cases':cases,'passed':vectors['passed']==vectors['total'] and all(x['valid'] for x in cases)}
