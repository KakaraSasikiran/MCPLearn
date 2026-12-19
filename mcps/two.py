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
            print(result.content[0].text)

            result_one = await  session.call_tool(
                "get_current_page_url",{
                    "url":"https://www.google.com"
                }
            )
            print(result_one.content[0].text)

            result_three = await  session.call_tool(
                "verify_title",{
                    "url":"https://www.google.com",
                    "expected_title":"Google"
                }
            )
            print(result_three.content[0].text)
            result_four = await session.call_tool(
                "capture_screenshot",{
                    "url":"https://www.google.com",
                    "filename":"screenshot.png",
                    "full_page":True,
                }
            )
            print(result_four.content[0].text)
            result_five = await  session.call_tool(
                "get_website_info",
                {
                    "url":"https://www.google.com"
                }
            )
            print(result_five.content[0].text)
            result_six = await session.call_tool(
                "get_all_links",
                {
                    "url":"https://www.amazon.in"
                }
            )
            print(result_six.content)
if __name__ == "__main__":
    asyncio.run(main())