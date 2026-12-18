import json, platform, sys
from pathlib import Path

def main():
    result={'python':platform.python_version(),'platform':platform.platform(),'repo_root':str(Path(__file__).parents[1]),'checks':[]}
    root=Path(__file__).parents[1]
    for rel in ['README.md','replay.sh','conformance','evidence/stage3','docs/terminal-release-gate.md']:
        result['checks'].append({'path':rel,'exists':(root/rel).exists()})
    result['ready']=all(x['exists'] for x in result['checks'])
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
