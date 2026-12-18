import importlib.util,json,sys
candidates=['mcp','fastmcp','modelcontextprotocol']
result=[]
for name in candidates:
 result.append({'package':name,'installed':importlib.util.find_spec(name) is not None})
print(json.dumps({'candidates':result,'decision':'use-independent-v2-until-separately-maintained-sdk-is available'},indent=2))
