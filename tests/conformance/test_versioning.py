import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[2]/'packages'))
from resurge_core.facts_compat import check_fact_compat
from resurge_core.policy_migration import migrate_policy
from resurge_core.version_replay import compare_replay_versions

def test_fact_minimum_remains_compatible():
    f={'ts':'2026-12-17T00:00:00Z','agent':'a','key':'k','value':'v','status':'VERIFIED','source':'实测','id':'optional'}
    assert check_fact_compat(f)['compatible']

def test_unknown_policy_migration_is_blocked():
    assert migrate_policy('future-v9')['status']=='blocked'

def test_changed_replay_requires_review():
    assert compare_replay_versions({'action':'escalate'},{'action':'retry'})['requires_review']
