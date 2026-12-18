import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.transport_report import normalize_transport_result
from resurge_core.replay_compare import compare_decisions

cases=[]
for name, code, effect in [('permission','PERMISSION_DENIED','none'),('timeout','TIMEOUT','unknown'),('disconnect','TRANSIENT_TRANSPORT','unknown')]:
    stdio=normalize_transport_result(transport='stdio',server_ref='fixture',tool_ref=name,request_digest='sha256:'+name,result={'error':{'code':code,'message':name},'observed_effect':effect,'is_error':True})
    http=normalize_transport_result(transport='streamable-http',server_ref='fixture',tool_ref=name,request_digest='sha256:'+name,result={'error':{'code':code,'message':name},'observed_effect':effect,'is_error':True})
    cases.append({'case':name,'stdio':stdio,'streamable-http':http,'equivalent':stdio['category']==http['category'] and stdio['observed_effect']==http['observed_effect']})
print(json.dumps({'total':len(cases),'passed':sum(x['equivalent'] for x in cases),'cases':cases},indent=2))
