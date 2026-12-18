import json,sys
from pathlib import Path
root=Path(__file__).parents[1]
required=['release/third-party-replay-result.template.json','release/resurge-rc1-replay.zip','docs/third-party-replay.md','evidence/release-gate.json']
missing=[x for x in required if not (root/x).exists()]
print(json.dumps({'ready':not missing,'missing':missing,'required_count':len(required)},indent=2))
sys.exit(0 if not missing else 1)
