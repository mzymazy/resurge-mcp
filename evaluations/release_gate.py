import json, subprocess, sys
from pathlib import Path
root=Path(__file__).parents[1]
def run(cmd):
    p=subprocess.run(cmd,cwd=root,shell=True,text=True,capture_output=True,env={**__import__('os').environ,'PYTHONPATH':'packages'})
    return {'command':cmd,'returncode':p.returncode,'stdout':p.stdout[-1000:],'stderr':p.stderr[-500:]}
checks=[run('python -m compileall -q packages evaluations'),run('python evaluations/run_stdlib_tests.py'),run('python -m resurge_cli vectors conformance'),run('python -m resurge_cli e2e evidence/stage3/e2e-cases.json'),run('./replay.sh'),run('python evaluations/redaction-report.py'),run('python evaluations/check_release_sources.py'),run('python evaluations/validate_ecosystem_case.py evidence/ecosystem-case.example.json')]
print(json.dumps({'checks':checks,'passed':all(x['returncode']==0 for x in checks)},indent=2))
sys.exit(0 if all(x['returncode']==0 for x in checks) else 1)
