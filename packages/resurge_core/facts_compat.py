from .facts import validate_fact, REQUIRED

def check_fact_compat(fact: dict) -> dict:
    errors=validate_fact(fact)
    missing=[k for k in REQUIRED if k not in fact]
    extensions=[k for k in fact if k not in REQUIRED]
    return {'compatible':not errors,'missing':missing,'extensions':extensions,'errors':errors}
