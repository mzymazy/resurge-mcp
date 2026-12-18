import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.attack_cases import check_attack
cases=json.load(open(Path(__file__).parents[1]/'evidence/stage3/identity-replay-attacks.json')); results=[dict({'name':c['name']},**check_attack(c)) for c in cases]
print(json.dumps({'total':len(results),'passed':sum(x['pass'] for x in results),'results':results},indent=2))
