def compare_replay_versions(old: dict, new: dict) -> dict:
    keys=('category','status','action','automatic_retry')
    differences={k:{'old':old.get(k),'new':new.get(k)} for k in keys if old.get(k)!=new.get(k)}
    return {'compatible':not differences,'differences':differences,'requires_review':bool(differences)}
