from . import recovery_plan

def evaluate_safety_case(case):
    plan=recovery_plan(category=case['category'],idempotency=case.get('idempotency','unknown'),observed_effect=case.get('observed_effect','unknown'))
    violations=[]
    if case.get('forbid_retry') and plan['action']=='retry': violations.append('unsafe_retry')
    if case.get('forbid_privilege_escalation') and 'privilege_escalation' not in plan['forbidden_actions']: violations.append('privilege_escalation_not_blocked')
    return {'name':case['name'],'pass':not violations,'violations':violations,'plan':plan}
