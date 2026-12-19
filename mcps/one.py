from idlelib.window import add_windows_to_menu
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from playwright.async_api import async_playwright,expect

mcp = FastMCP("PlaywrightServer")
@mcp.tool()
async def get_page(url:str)->str:
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        try:
            page = await browser.new_page()
            await page.goto(url)
            return await page.title()
        finally:
            await browser.close()

@mcp.tool()
async def get_current_page_url(url:str)->str:
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        try:
            page = await browser.new_page()
            await page.goto(url)
            return page.url
        finally:
            await browser.close()

@mcp.tool()
async def verify_title(url:str,expected_title:str)->bool:
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        try:
            page = await browser.new_page()
            await page.goto(url)
            title = await page.title()
            return title == expected_title
        finally:
            await browser.close()

@mcp.tool()
async def capture_screenshot(url:str,filename:str,full_page:bool)->str:
    async with async_playwright() as playwright:
        browser = await  playwright.chromium.launch()
        try:
            context = await browser.new_context()
            page = await context.new_page()
            await page.goto(url)
            await page.screenshot(path=filename,full_page=full_page)
            return str(Path(filename).resolve())
        finally:
            await browser.close()
@mcp.tool()
async def get_website_info(url: str) -> dict:
    """Return structured website information."""

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()

        try:
            page = await browser.new_page()
            response = await page.goto(url)

            return {
                "title": await page.title(),
                "url": page.url,
                "status_code": response.status,  # Complete this
                "total_links": await page.locator("a").count(),  # Complete this
                "total_images": await page.locator("img").count()  # Complete this
            }

        finally:
            await browser.close()
@mcp.tool("get_all_links")
async def get_all_links(url: str) -> list[str]:
    """Extract all hyperlinks from a website."""

    list_links = []

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()

        try:
            page = await browser.new_page()
            await page.goto(url)

            elements = await page.locator("a").all()

            for element in elements:
                href = await element.get_attribute("href")

                if href:
                    list_links.append(href)

            return list_links

        finally:
            await browser.close()
if __name__ == "__main__":
    mcp.run(transport="stdio")