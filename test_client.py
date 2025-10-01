import asyncio
from fastmcp import Client

async def test_server():
    async with Client("http://127.0.0.1:8000/mcp") as client:
        # Test the 'echo' tool
        print("Testing echo tool...")
        response = await client.call_tool("echo", {"text": "Hello, MCP!"})
        print("Echo response:", response)

        # Test the 'add_numbers' tool
        print("\nTesting add_numbers tool...")
        response = await client.call_tool("add_numbers", {"a": 5, "b": 3})
        print("Add numbers response:", response)

        # Test the 'list_tools' tool
        print("\nTesting list_tools...")
        response = await client.call_tool("list_tools", {})
        print("List tools response:", response)

if __name__ == "__main__":
    asyncio.run(test_server())
