import json
from pathlib import Path
root=Path(__file__).parents[1]
required=['release/protocol-freeze.json','schemas/ecosystem-case.schema.json','release/adapter-contribution-template.md','release/resurge-rc1-replay.zip','docs/ecosystem-validation.md']
missing=[x for x in required if not (root/x).exists()]
print(json.dumps({'ready_for_ecosystem_validation':not missing,'missing':missing,'required_artifacts':len(required)},indent=2))
