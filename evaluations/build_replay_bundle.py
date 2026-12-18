import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from resurge_core.replay_bundle import build_bundle
build_bundle(Path(__file__).parents[1],Path(__file__).parents[1]/'evidence/replay-bundle.json')
print('replay bundle: created')
