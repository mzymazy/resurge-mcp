import json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('release/second-sdk-experiment-template.json')
d=json.loads(p.read_text()); required=['adapter_name','sdk_name','sdk_version','runtime','transport','commit','cases','replay_command','limitations']
missing=[x for x in required if not d.get(x)]
statuses=[v.get('status') for v in d.get('cases',{}).values()]
ready=not missing and all(x in {'passed','partial_failure','failed'} for x in statuses) and d.get('claims_allowed') is True
print(json.dumps({'valid_shape':not missing,'missing':missing,'case_statuses':statuses,'claims_allowed':d.get('claims_allowed',False),'ready_for_claim':ready},indent=2))
sys.exit(0 if not missing else 1)
