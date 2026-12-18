import json,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('evidence/ecosystem-case.example.json')
d=json.loads(p.read_text()); required=['case_id','sdk','transport','tool_ref','request_digest','raw_result','normalized_event','expected_policy']
missing=[x for x in required if x not in d]
ng=d.get('normalized_event',{}); fields=['server_ref','tool_ref','request_digest','observed_effect']
missing_fields=[x for x in fields if x not in ng]
print(json.dumps({'valid':not missing and not missing_fields,'missing':missing,'missing_normalized_fields':missing_fields},indent=2))
sys.exit(0 if not missing and not missing_fields else 1)
