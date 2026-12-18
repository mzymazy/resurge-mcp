import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.manifest_verify import verify
print(json.dumps(verify(Path(__file__).parents[1]/'evidence/package-manifest.json'),indent=2))
