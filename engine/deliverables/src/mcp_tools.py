
"""Connect LangChain to the local MCP exchange-rate server."""

import asyncio
import sys
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient


SERVER_PATH = Path(__file__).resolve().parent / "mcp_egp_server.py"


async def load_exchange_tools():
    client = MultiServerMCPClient(
        {
            "egp_oracle": {
                "command": sys.executable,
                "args": [str(SERVER_PATH)],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()
    return tools


async def test_mcp():
    tools = await load_exchange_tools()

    print("Available MCP tools:", [tool.name for tool in tools])

    exchange_tool = next(
        tool for tool in tools
        if tool.name == "fetch_egp_rate"
    )

    result = await exchange_tool.ainvoke(
        {"base_currency": "USD"}
    )

    print("MCP Exchange Rate Result:", result)


if __name__ == "__main__":
    asyncio.run(test_mcp())
