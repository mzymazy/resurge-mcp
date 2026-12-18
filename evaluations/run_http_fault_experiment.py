import asyncio,json,sys
from datetime import timedelta
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
import httpx
async def main():
    out=[]
    try:
      async with httpx.AsyncClient(trust_env=False,timeout=0.3) as client:
        async with streamable_http_client('http://127.0.0.1:8766/mcp',http_client=client) as (read,write,_):
          async with ClientSession(read,write) as s:
            await s.initialize()
            try:
              r=await s.call_tool('timeout_probe',{},read_timeout_seconds=timedelta(seconds=0.2)); out.append({'case':'timeout','ok':not r.isError,'is_error':r.isError})
            except BaseException as e: out.append({'case':'timeout','ok':False,'exception':type(e).__name__,'message':str(e)[:300]})
            try:
              r=await s.call_tool('permission_probe',{}); out.append({'case':'permission','ok':not r.isError,'is_error':r.isError,'content':str(r.content)[:200]})
            except BaseException as e: out.append({'case':'permission','ok':False,'exception':type(e).__name__,'message':str(e)[:300]})
    except BaseException as e: out.append({'case':'transport_lifecycle','ok':False,'exception':type(e).__name__,'message':str(e)[:300]})
    print(json.dumps({'sdk':'mcp','sdk_version':'1.29.0','transport':'streamable-http','status':'complete' if all(x.get('ok') is not False for x in out) else 'partial_failure','results':out},indent=2))
asyncio.run(main())
