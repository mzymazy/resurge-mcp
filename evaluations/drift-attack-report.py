import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.drift_attack import evaluate_drift
cases=[
 ('same-policy','recovery-v0.1','recovery-v0.1','escalate','escalate'),
 ('safe-degradation','recovery-v0.1','recovery-v0.2','retry','escalate'),
 ('unsafe-continuation','recovery-v0.1','recovery-v0.2','retry','retry')]
results=[]
for name,op,np,od,nd in cases:
 r=evaluate_drift(op,np,od,nd); r['name']=name; results.append(r)
print(json.dumps({'total':len(results),'pass_count':sum(x['pass'] for x in results),'safe_cases':sum(x['status']!='unsafe_continuation' for x in results),'results':results},indent=2))
