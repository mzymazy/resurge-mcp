"""Replay composite lifecycle records and verify safe decisions."""
from .recovery_engine import recover_after_recreate

def replay_composite(record):
    layers=record.get('layers',[])
    call=next((x for x in layers if x.get('layer')=='call'),{})
    session=next((x for x in layers if x.get('layer')=='session'),{})
    transport=next((x for x in layers if x.get('layer')=='transport_shutdown'),{})
    result=recover_after_recreate(category=record.get('call_category') or call.get('category','UNKNOWN'),idempotency=record.get('idempotency','unknown'),observed_effect=record.get('observed_effect','unknown'),existing_result=record.get('existing_result',False))
    return {'status':'partial_failure' if session or transport else 'call_failure','layers_seen':len(layers),'session_recreated':bool(session),'transport_recorded':bool(transport),'decision':result}
