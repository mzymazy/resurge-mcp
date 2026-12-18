from .conformance import run_directory
from .replay_engine import replay_composite

def terminal_report(vector_dir, composite_record):
    vectors=run_directory(vector_dir)
    replay=replay_composite(composite_record)
    return {'vectors':vectors,'composite_replay':replay,'terminal_pass':vectors['passed']==vectors['total'] and replay['decision']['automatic_retry'] is False}
