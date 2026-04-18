from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a:int, b:int) -> int:
    """Adds two numbers together.

    Args:
        a (int): The first number.
        b (int): The second number.

    Returns:
        int: The sum of the two numbers.
    """
    return a + b

@mcp.tool()
def multiply(a:int, b:int) -> int:
    """Multiplies two numbers together.

    Args:
        a (int): The first number.
        b (int): The second number.

    Returns:
        int: The product of the two numbers.
    """
    return a * b


## the transport=stdio argument tells server to:
## use standard input and output(stdin and stdout) to receive and respond to tool function calls
if __name__ == "__main__":
    mcp.run(transport="stdio")