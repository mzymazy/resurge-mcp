import json
from pathlib import Path
root=Path(__file__).parents[1]; cases=[]
for p in sorted((root/'evidence').rglob('*.json')):
 try:
  d=json.loads(p.read_text())
  if isinstance(d,dict) and 'case_id' in d: cases.append({'path':str(p.relative_to(root)),'case_id':d['case_id'],'sdk':d.get('sdk'),'transport':d.get('transport')})
 except Exception: pass
print(json.dumps({'total':len(cases),'cases':cases},indent=2))
