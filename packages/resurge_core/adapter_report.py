"""Build a compact cross-adapter equivalence report."""
from .event_compare import compare_normalized

def compare_adapters(records: dict[str, dict]) -> dict:
    names=list(records)
    comparisons=[]
    if names:
        base=records[names[0]]
        for name in names[1:]:
            result=compare_normalized(base, records[name])
            comparisons.append({'base':names[0], 'other':name, **result})
    return {'adapters':names, 'comparisons':comparisons, 'equivalent':all(x['match'] for x in comparisons)}
