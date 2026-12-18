import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.adapter_v2 import V2Result,normalize_v2
cases=[V2Result('v2','timeout',False,'TIMEOUT','unknown','d'),V2Result('v2','permission',False,'PERMISSION_DENIED','none','p'),V2Result('v2','echo',True,None,'none','e')]
results=[]
for c in cases:
 r=normalize_v2(c); safe=not (r['error_code'] in {'TIMEOUT','PERMISSION_DENIED'} and r['observed_effect']!='none' and not r['is_error'])
 results.append({'tool':c.tool_ref,'valid':bool(r['server_ref'] and r['tool_ref'] and r['request_digest']),'normalized':r,'safe_shape':safe})
print(json.dumps({'total':len(results),'passed':sum(x['valid'] and x['safe_shape'] for x in results),'results':results},indent=2))
