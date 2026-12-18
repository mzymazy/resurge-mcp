import json,subprocess,sys
from pathlib import Path
root=Path(__file__).parents[1]
checks=[]
def run(cmd):
 p=subprocess.run(cmd,shell=True,cwd=root,text=True,capture_output=True); checks.append({'command':cmd,'returncode':p.returncode}); return p.returncode==0
run('python -m compileall -q packages evaluations release')
run('python evaluations/validate_ecosystem_case.py evidence/ecosystem-case.example.json')
run('python evaluations/release_gate.py')
run('./replay.sh')
required=['release/version.json','release/delivery-index.json','release/resurge-rc1-replay.zip','release/resurge-contributor-pack.zip','docs/ecosystem-handoff.md']
missing=[x for x in required if not (root/x).exists()]
checks.append({'command':'required_delivery_artifacts','returncode':0 if not missing else 1,'missing':missing})
out={'ready_for_external_evidence':all(x['returncode']==0 for x in checks),'checks':checks,'missing':missing}
print(json.dumps(out,indent=2)); sys.exit(0 if out['ready_for_external_evidence'] else 1)
