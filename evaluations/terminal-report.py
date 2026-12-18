import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.terminal_conformance import terminal_report
record=json.load(open(Path(__file__).parents[1]/'evidence/stage3/recovery-replay.json'))
print(json.dumps(terminal_report(Path(__file__).parents[1]/'conformance',record),indent=2))
