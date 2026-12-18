import json,subprocess,sys
checks=[]
def run(cmd):
 p=subprocess.run(cmd,shell=True,text=True,capture_output=True); checks.append({'command':cmd,'returncode':p.returncode}); return p.returncode==0
run('python -m compileall -q packages evaluations release')
run('PYTHONPATH=packages python -m resurge_cli vectors conformance')
run('PYTHONPATH=packages python -m resurge_cli e2e evidence/stage3/e2e-cases.json')
run('./replay.sh')
run('python evaluations/ecosystem_readiness.py')
print(json.dumps({'mature_for_pre_ecosystem_validation':all(x['returncode']==0 for x in checks),'checks':checks},indent=2))
sys.exit(0 if all(x['returncode']==0 for x in checks) else 1)
