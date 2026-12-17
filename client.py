import  asyncio
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    server_parameters = StdioServerParameters(
        command="python",
        args=["server.py"],
    )

    async with stdio_client(server_parameters) as (read,write):
        async with ClientSession(read,write) as session:
            await  session.initialize()
            tools = await  session.call_tool(
                "add",
                arguments={"a":11,"b":22},
            )
            print("Result",tools.content)



asyncio.run(main())