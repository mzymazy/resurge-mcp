import json
from pathlib import Path
p=Path('release/stable-blocker-status.json'); d=json.loads(p.read_text())
open_items=[k for k,v in d['blockers'].items() if v['status']!='closed']
print(json.dumps({'stable_ready':not open_items,'open_items':open_items,'local_gate':d['local_gate']},indent=2))
