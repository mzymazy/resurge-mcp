import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "packages"))
from resurge_core.adapter import ToolCall
from resurge_core.normalize import normalize_failure
from resurge_core.subprocess_adapter import SubprocessAdapter

root = Path(__file__).parent
command = [sys.executable, str(root / "fake_mcp_process.py")]
adapter = SubprocessAdapter(command)
results = []
for tool, idem in [("discover", "yes"), ("echo", "yes"), ("permission", "yes"), ("timeout", "unknown")]:
    result = adapter.call(ToolCall("fake-mcp", tool, {"q":"x"}, "sha256:req-" + tool, idem))
    record = {"tool": tool, "ok": result.ok, "observed_effect": result.observed_effect}
    if not result.ok:
        record["normalized"] = normalize_failure(server_ref="fake-mcp", tool_ref=tool, agent="resurge/experiment", request={"q":"x"}, raw_error=result.error, transport="subprocess", idempotency=idem, observed_effect=result.observed_effect, ts="2026-12-17T00:00:00Z")
    results.append(record)
print(json.dumps({"total": len(results), "results": results}, indent=2))
