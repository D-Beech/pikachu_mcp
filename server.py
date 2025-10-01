from fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP("Minimal MCP Server")

# Define tools
@mcp.tool()
def echo(text: str) -> str:
    """Returns the input text."""
    return text

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Adds two numbers together."""
    return a + b

#This one is the important one for the llm to know what tools are available to it
@mcp.tool()
def list_tools() -> str:
    """Returns a list of all available tools."""
    tools = [
        "echo(text: str) - Returns the input text",
        "add_numbers(a: int, b: int) - Adds two numbers together", 
        "list_tools() - Returns a list of all available tools"
    ]
    return "\n".join(tools)

# Run the server
if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000)
