from mcp.server.fastmcp import FastMCP

mcp = FastMCP('Resurge Experiment Server')

@mcp.tool()
def echo(value: str) -> str:
    return value

@mcp.tool()
def permission_probe() -> str:
    raise PermissionError('fixture permission denied')

@mcp.tool()
def timeout_probe() -> str:
    import time
    time.sleep(2)
    return 'late'

if __name__ == '__main__':
    mcp.run('stdio')
