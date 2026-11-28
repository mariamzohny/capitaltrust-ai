
"""MCP server for EGP exchange rates."""

from datetime import datetime, timezone
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    name="CapitalTrust_EGP_Oracle"
)


@mcp.tool()
def fetch_egp_rate(base_currency: str = "USD") -> dict:
    """Return a mock exchange rate for testing."""

    base_currency = base_currency.upper().strip()

    mock_rates = {
        "USD": 47.85,
        "EUR": 52.10,
        "GBP": 61.20,
    }

    if base_currency not in mock_rates:
        raise ValueError(
            f"Unsupported currency: {base_currency}"
        )

    return {
        "base": base_currency,
        "target": "EGP",
        "rate": mock_rates[base_currency],
        "source": "CBE_MOCK",
        "is_mock": True,
        "last_updated": datetime.now(timezone.utc).isoformat()
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
