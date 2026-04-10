import base64
from mcp.server.fastmcp import FastMCP


def register_heavy_tools(mcp: FastMCP, app):
    @mcp.tool()
    async def get_full_html() -> dict:
        """Get full page HTML (high token cost - use only when needed)."""
        page = app.state.page
        return {"type": "tool_result", "content": {"html": await page.content()}}

    @mcp.tool()
    async def take_screenshot() -> dict:
        """Take screenshot as base64 (high token cost)."""
        page = app.state.page
        screenshot = await page.screenshot(full_page=True)
        return {"type": "tool_result", "content": {"screenshot_base64": base64.b64encode(screenshot).decode()}}
