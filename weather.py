from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Gets the weather for a given location."""
    return f"It' always rainiy in Bengaluru"


##In the Streamable HTTP transport, the server operates as an independent process that can handle multiple client connections. This transport uses HTTP POST and GET requests. 
if __name__ == "__main__":
    mcp.run(transport="streamable-http")