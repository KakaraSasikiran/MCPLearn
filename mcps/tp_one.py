"""
transport=streamable-http
"""

from mcp.server.fastmcp import FastMCP
from playwright.async_api import async_playwright

mcp = FastMCP(
    "PlaywrightServer",
    port=8000
)

@mcp.tool()
async def get_page_title(url:str)->str:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        try:
            page = await browser.new_page()
            await page.goto(url)
            return await page.title()
        finally:
            await browser.close()

if __name__ == '__main__':
    mcp.run(transport="streamable-http")