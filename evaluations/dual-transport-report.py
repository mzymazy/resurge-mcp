import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parents[1] / 'packages'))
from resurge_core.transport_report import normalize_transport_result
stdio={'transport':'stdio','server_ref':'real-mcp-fixture','tool_ref':'permission_probe','request_digest':'sha256:req','result':{'error':{'code':'PERMISSION_DENIED','message':'fixture permission denied'},'observed_effect':'none','is_error':True}}
http={'transport':'streamable-http','server_ref':'real-mcp-fixture','tool_ref':'permission_probe','request_digest':'sha256:req','result':{'error':{'code':'PERMISSION_DENIED','message':'Error executing tool permission_probe: fixture permission denied'},'observed_effect':'none','is_error':True}}
result={'stdio':normalize_transport_result(**stdio),'streamable-http':normalize_transport_result(**http)}
result['equivalent_governance']=result['stdio']['category']==result['streamable-http']['category'] and result['stdio']['observed_effect']==result['streamable-http']['observed_effect']
print(json.dumps(result,indent=2))
