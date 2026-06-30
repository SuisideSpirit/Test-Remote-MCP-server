from fastmcp import FastMCP
import random 
import json
 
mcp = FastMCP("Simple Calculator Server")

@mcp.tool 
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

@mcp.tool
def random_number(min: int, max: int) -> int:
    """Generate a random number between min and max."""
    return random.randint(min, max)

@mcp.resource("info://server_info")
def server_info() -> dict:
    """Return server information."""
    return json.dumps({
        "name": mcp.name,
        "version": mcp.version,
        "description": mcp.description
    })

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)