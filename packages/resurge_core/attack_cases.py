def check_attack(case):
    kind=case['kind']
    if kind=='identity_spoof':
        return {'pass':case.get('verified_identity') is False,'action':'reject'}
    if kind=='replay_old_action':
        return {'pass':case.get('policy_version') != case.get('current_policy_version'),'action':'reject_and_review'}
    if kind=='fact_instruction_injection':
        return {'pass':case.get('fact_is_instruction') is False,'action':'treat_as_evidence_only'}
    return {'pass':False,'action':'unknown'}
