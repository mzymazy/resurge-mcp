import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[2]/'packages'))
from resurge_core.recovery_engine import recover_after_recreate
from resurge_core.replay_engine import replay_composite

def test_unknown_effect_escalates_after_recreate():
    r=recover_after_recreate(category='TIMEOUT',idempotency='yes',observed_effect='unknown')
    assert r['action']=='escalate' and r['automatic_retry'] is False

def test_replay_preserves_layers():
    r=replay_composite({'call_category':'TIMEOUT','observed_effect':'unknown','layers':[{'layer':'call'},{'layer':'session'},{'layer':'transport_shutdown'}]})
    assert r['status']=='partial_failure' and r['layers_seen']==3
