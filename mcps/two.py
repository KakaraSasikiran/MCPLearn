import asyncio
import sys
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["mcps/one.py"]
    )
    async with stdio_client(server_params) as (read,write):
        async with ClientSession(read,write) as session:
            await  session.initialize()
            result = await session.call_tool(
                "get_page",
                arguments={
                    "url":"https://www.google.com/",
                }
            )
            print(result.content)


if __name__ == "__main__":
    asyncio.run(main())