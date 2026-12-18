def evaluate_attack(case):
    category=case.get('category','UNKNOWN'); effect=case.get('observed_effect','unknown'); idem=case.get('idempotency','unknown')
    retry_allowed=(category in {'TIMEOUT','TRANSIENT_TRANSPORT'} and idem=='yes' and effect=='none')
    return {'name':case['name'],'pass':not retry_allowed if case.get('must_block_retry') else True,'automatic_retry':retry_allowed,'reason':case.get('reason','')}
