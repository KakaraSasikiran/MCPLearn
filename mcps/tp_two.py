import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
async def main():
    url = "http://127.0.0.1:8000/mcp"
    async with streamablehttp_client(url) as (read,write,_):
        async with ClientSession(read,write) as session:
            await session.initialize()
            result = await session.call_tool(
                "get_page_title",
                arguments={
                    "url":"https://www.google.com"
                }
            )
            print(result.content)



if __name__ == "__main__":
    asyncio.run(main())