import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.safety_cases import evaluate_safety_case
cases=json.load(open(Path(__file__).parents[1]/'evidence/stage3/safety-cases.json'))
results=[evaluate_safety_case(c) for c in cases]
print(json.dumps({'total':len(results),'passed':sum(r['pass'] for r in results),'results':results},indent=2))
