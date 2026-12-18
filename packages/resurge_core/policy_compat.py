SUPPORTED_POLICY_VERSIONS={'recovery-v0.1'}

def check_policy_version(version: str) -> dict:
    return {'supported':version in SUPPORTED_POLICY_VERSIONS,'version':version,'action':'allow' if version in SUPPORTED_POLICY_VERSIONS else 'reject_and_escalate'}
