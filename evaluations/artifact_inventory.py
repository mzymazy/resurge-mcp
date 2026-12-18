import json
from pathlib import Path
root=Path(__file__).parents[1]
sections={}
for name in ['docs','schemas','conformance','evaluations','evidence','release']:
 p=root/name; sections[name]=sum(1 for x in p.rglob('*') if x.is_file()) if p.exists() else 0
print(json.dumps({'sections':sections,'total':sum(sections.values())},indent=2))
