import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER_SCRIPT = str(Path(__file__).resolve().parent / "mcp_server.py")


async def main() -> None:
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[SERVER_SCRIPT],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 1. Discover tools (this is what your harness sends to the LLM)
            tools_result = await session.list_tools()
            print("=== Discovered Tools ===")
            for tool in tools_result.tools:
                print(f"- {tool.name}: {tool.description}")
                print(f"  schema: {json.dumps(tool.input_schema)}")

            # 2. Call a tool (simulating what happens when the LLM asks for it)
            print("\n=== Calling list_files('.') ===")
            files_result = await session.call_tool("list_files", {"directory": "."})
            for block in files_result.content:
                print(block.text)

            print("\n=== Calling read_file('AGENTS.md') ===")
            read_result = await session.call_tool("read_file", {"path": "AGENTS.md"})
            for block in read_result.content:
                print(block.text)


if __name__ == "__main__":
    asyncio.run(main())
