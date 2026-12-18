import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[2]/'packages'))
from resurge_core.error_classifier import classify_error

def test_permission_text_is_classified():
    assert classify_error(error_text='Error executing tool: fixture permission denied')=='PERMISSION_DENIED'

def test_unknown_error_does_not_guess():
    assert classify_error(error_code='SOMETHING_NEW',error_text='opaque')=='UNKNOWN'
