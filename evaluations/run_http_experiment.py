import asyncio,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/'packages'))
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
import httpx
async def main():
    out=[]
    async with httpx.AsyncClient(trust_env=False) as client:
      async with streamable_http_client('http://127.0.0.1:8765/mcp', http_client=client) as (read,write,_):
          async with ClientSession(read,write) as s:
            await s.initialize(); tools=await s.list_tools(); out.append({'case':'discover','ok':True,'tools':[t.name for t in tools.tools]})
            r=await s.call_tool('echo',{'value':'resurge'}); out.append({'case':'success','ok':not r.isError,'content':str(r.content)[:200]})
            r=await s.call_tool('permission_probe',{}); out.append({'case':'permission_failure','ok':not r.isError,'is_error':r.isError,'content':str(r.content)[:200]})
    print(json.dumps({'sdk':'mcp','sdk_version':'1.29.0','transport':'streamable-http','results':out},indent=2))
asyncio.run(main())
