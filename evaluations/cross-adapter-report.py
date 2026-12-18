import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / 'packages'))
from resurge_core.adapter_report import compare_adapters
base={"server_ref":"s","tool_ref":"timeout_probe","error_code":"TIMEOUT","request_digest":"sha256:req","idempotency":"unknown","observed_effect":"unknown"}
http=dict(base, transport="streamable-http")
stdio=dict(base, transport="stdio")
print(json.dumps(compare_adapters({"stdio":stdio,"streamable-http":http}), indent=2))
