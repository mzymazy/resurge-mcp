import asyncio, json, sys
from datetime import timedelta
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / 'packages'))
from mcp import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters
from resurge_core.normalize import normalize_failure

async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name('real_mcp_server.py'))])
    results = []
    experiment_error = None
    try:
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = await session.list_tools()
                results.append({'case':'discover','ok':True,'tool_count':len(tools.tools),'tool_names':[t.name for t in tools.tools]})
                ok = await session.call_tool('echo', {'value':'resurge'})
                results.append({'case':'success','ok':not ok.isError,'content':str(ok.content)[:200]})
                denied = await session.call_tool('permission_probe', {})
                results.append({'case':'permission_failure','ok':not denied.isError,'is_error':denied.isError,'content':str(denied.content)[:200], 'normalized':normalize_failure(server_ref='real-mcp-fixture',tool_ref='permission_probe',agent='resurge/real-experiment',request={},raw_error={'code':'PERMISSION_DENIED','content':str(denied.content)[:200]},transport='stdio',idempotency='unknown',observed_effect='none',ts='2026-12-17T00:00:00Z')})
                try:
                    timed = await session.call_tool('timeout_probe', {}, read_timeout_seconds=timedelta(seconds=0.2))
                    results.append({'case':'timeout_failure','ok':not timed.isError,'is_error':timed.isError,'content':str(timed.content)[:200]})
                except Exception as exc:
                    results.append({'case':'timeout_failure','ok':False,'exception':type(exc).__name__,'message':str(exc)[:200], 'normalized':normalize_failure(server_ref='real-mcp-fixture',tool_ref='timeout_probe',agent='resurge/real-experiment',request={},raw_error={'code':'TIMEOUT','message':str(exc)[:200]},transport='stdio',idempotency='unknown',observed_effect='unknown',ts='2026-12-17T00:00:00Z')})
    except BaseException as exc:
        experiment_error = {'type': type(exc).__name__, 'message': str(exc)[:500]}
    output = {'sdk':'mcp','sdk_version':'1.29.0','status':'partial_failure' if experiment_error else 'complete','results':results}
    if experiment_error:
        output['failure_layers'] = {'call': 'timeout_probe', 'transport_shutdown': experiment_error['type']}
    if experiment_error:
        output['shutdown_error'] = experiment_error
    print(json.dumps(output, indent=2, default=str))

asyncio.run(main())
