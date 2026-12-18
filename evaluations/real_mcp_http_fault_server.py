from mcp.server.fastmcp import FastMCP
import time
mcp=FastMCP('Resurge HTTP Fault Server',host='127.0.0.1',port=8766)
@mcp.tool()
def timeout_probe()->str: time.sleep(2); return 'late'
@mcp.tool()
def permission_probe()->str: raise PermissionError('fixture permission denied')
if __name__=='__main__': mcp.run('streamable-http')
