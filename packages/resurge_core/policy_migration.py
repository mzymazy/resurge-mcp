from .policy_compat import check_policy_version

def migrate_policy(version: str) -> dict:
    check=check_policy_version(version)
    if check['supported']:
        return {'status':'ready','source':version,'target':version,'lossless':True}
    return {'status':'blocked','source':version,'target':None,'lossless':False,'reason':'unknown policy cannot be silently migrated'}
