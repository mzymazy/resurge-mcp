"""Execute protocol-neutral Resurge conformance vectors."""
import json
from pathlib import Path
from . import recovery_plan
from .composite_classifier import classify_layers

def run_vector(vector: dict) -> dict:
    data = vector['input']
    if 'call_category' in data or 'transport_error' in data:
        actual = classify_layers(data.get('call_category'), data.get('transport_error'), data.get('observed_effect','unknown'))
    else:
        plan = recovery_plan(category=data['category'], idempotency=data.get('idempotency','unknown'), observed_effect=data.get('observed_effect','none'))
        actual = {"action": plan['action'], "automatic_retry": plan['action']=='retry' and plan['max_attempts'] > 0}
    expected = vector['required']
    differences = {k:{'expected':v,'actual':actual.get(k)} for k,v in expected.items() if actual.get(k)!=v}
    return {'id': vector['id'], 'pass': not differences, 'differences': differences, 'actual': actual}

def run_directory(directory: str | Path) -> dict:
    results=[run_vector(json.loads(p.read_text())) for p in sorted(Path(directory).glob('*.json'))]
    return {'total':len(results), 'passed':sum(x['pass'] for x in results), 'results':results}
