import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


SERVER_PATH = Path(__file__).resolve().parent / "server.py"

server_params = StdioServerParameters(
    command=sys.executable,
    args=[str(SERVER_PATH)]
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # 1. Initialize connection
            await session.initialize()

            print("Connected to MCP Server!")

            # 2. Discover available tools
            tools = await session.list_tools()

            print("\n--- Available Tools ---")

            for tool in tools.tools:
                print(f"\nName: {tool.name}")
                print(f"Description: {tool.description}")
                print(f"Schema: {tool.input_schema}")

            # 3. Execute a tool
            print("\n--- Executing Tool ---")

            result = await session.call_tool(
                "calculate_average",
                arguments={
                    "numbers": [100, 200, 300]
                }
            )

            # 4. Display result
            print("\n--- Result ---")
            print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())