"""Runnable independent adapter experiment using the v2 contract."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.adapter_v2 import V2Result, normalize_v2
cases=[
 normalize_v2(V2Result('second-sdk-fixture','echo',True,None,'none','sha256:echo')),
 normalize_v2(V2Result('second-sdk-fixture','permission',False,'PERMISSION_DENIED','none','sha256:permission')),
 normalize_v2(V2Result('second-sdk-fixture','timeout',False,'TIMEOUT','unknown','sha256:timeout'))]
print(json.dumps({'adapter_name':'resurge-independent-v2','sdk_name':'protocol-neutral-fixture','sdk_version':'v2','runtime':sys.version.split()[0],'transport':'fixture','cases':cases,'claims_allowed':False},indent=2))
