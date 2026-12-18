#!/usr/bin/env python3
import json, sys
request = json.loads(sys.stdin.read())
tool = request.get("tool_ref")
if tool == "discover":
    print(json.dumps({"ok": True, "value": [{"server_ref":"fake-mcp", "tool_ref":"echo", "schema_digest":"sha256:echo-v1"}], "observed_effect":"none"}))
elif tool == "echo":
    print(json.dumps({"ok": True, "value": request.get("arguments", {}), "observed_effect":"none"}))
elif tool == "permission":
    print(json.dumps({"ok": False, "error": {"code":"PERMISSION_DENIED", "message":"fixture permission failure"}, "observed_effect":"none"}))
elif tool == "timeout":
    print(json.dumps({"ok": False, "error": {"code":"TIMEOUT", "message":"fixture timeout"}, "observed_effect":"unknown"}))
else:
    print(json.dumps({"ok": False, "error": {"code":"TOOL_UNAVAILABLE"}, "observed_effect":"none"}))
