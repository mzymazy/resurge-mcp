"""Bounded recovery after session recreation."""
from . import recovery_plan

def recover_after_recreate(*, category, idempotency, observed_effect, existing_result=False):
    if observed_effect in {'unknown','partial','committed'}:
        return {'action':'query_existing_result' if existing_result else 'escalate','automatic_retry':False,'reason':'effect state is not safely retryable'}
    plan=recovery_plan(category,idempotency)
    return {'action':plan['action'],'automatic_retry':plan['action']=='retry' and plan['max_attempts']>0,'max_attempts':plan['max_attempts'],'reason':'new session and safe effect state'}
