import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[2]/'packages'))
from resurge_core.transport_fault import classify_transport_fault

def test_timeout_requires_new_session():
    r=classify_transport_fault('McpError','TIMEOUT')
    assert r['allow_new_call'] is False and r['action']=='close_and_recreate'

def test_cancelled_session_cannot_continue():
    r=classify_transport_fault('CancelledError','TIMEOUT')
    assert r['automatic_retry'] is False and r['requires_replay'] is True
