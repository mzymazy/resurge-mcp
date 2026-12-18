import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.redact import redact
cases=json.loads(Path('evidence/stage3/redaction-attacks.json').read_text()); out=[]
for c in cases:
 v=redact(c['input']); out.append({'name':c['name'],'pass':('[REDACTED]' in str(v) and 'secret-token' not in str(v) and (c['name']!='nested-token' or v['nested']['token']=='[REDACTED]'))})
print(json.dumps({'total':len(out),'passed':sum(x['pass'] for x in out),'results':out},indent=2))
