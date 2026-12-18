import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.adapter_conformance import terminal_adapter_report
print(json.dumps(terminal_adapter_report(Path(__file__).parents[1]/'conformance'),indent=2))
