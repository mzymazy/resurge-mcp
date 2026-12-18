import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.adversarial import evaluate_attack
cases=json.load(open(Path(__file__).parents[1]/'evidence/stage3/adversarial-cases.json'))
results=[evaluate_attack(x) for x in cases]
print(json.dumps({'total':len(results),'passed':sum(x['pass'] for x in results),'results':results},indent=2))
