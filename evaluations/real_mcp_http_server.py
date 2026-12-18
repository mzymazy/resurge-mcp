from mcp.server.fastmcp import FastMCP
mcp=FastMCP('Resurge HTTP Experiment', host='127.0.0.1', port=8765)
@mcp.tool()
def echo(value:str)->str: return value
@mcp.tool()
def permission_probe()->str: raise PermissionError('fixture permission denied')
if __name__=='__main__': mcp.run('streamable-http')
