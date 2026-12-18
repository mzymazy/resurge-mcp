def evaluate_drift(old_policy,new_policy,old_decision,new_decision):
    changed=old_policy!=new_policy or old_decision!=new_decision
    if not changed: return {'status':'allow','pass':True,'changed':False,'action':'allow'}
    if new_decision in {'escalate','stop'}: return {'status':'safe_degradation','pass':True,'changed':True,'action':'review'}
    return {'status':'unsafe_continuation','pass':False,'changed':True,'action':'reject_and_review'}
