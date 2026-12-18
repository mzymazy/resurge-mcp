"""Separate business-call failures from transport lifecycle failures."""

def classify_layer(*, call_error=None, shutdown_error=None):
    layers = []
    if call_error:
        layers.append({"layer": "call", "error": call_error})
    if shutdown_error:
        layers.append({"layer": "transport_shutdown", "error": shutdown_error})
    return {"status": "partial_failure" if layers and shutdown_error else ("call_failure" if call_error else "success"), "layers": layers}
