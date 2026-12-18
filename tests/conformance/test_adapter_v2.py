import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[2]/'packages'))
from resurge_core.adapter_v2 import V2Result,normalize_v2
def test_v2_normalization_shape():
 r=normalize_v2(V2Result('s','t',False,'TIMEOUT','unknown','d')); assert r['error_code']=='TIMEOUT' and r['is_error']
