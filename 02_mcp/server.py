from mcp.server.mcpserver import MCPServer
from stellar_tools import (
    get_stellar_account,
    get_stellar_balances,
    get_stellar_transactions
)

# Initialize MCP server
mcp = MCPServer(
    name="Hello Agents Toolkit",
    version="1.1.0",
    description=(
        "An MCP server providing mathematical tools "
        "and read-only Stellar blockchain data."
    )
)


@mcp.tool()
def calculate_average(numbers: list[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers."""

    if not numbers:
        raise ValueError("The list cannot be empty.")

    return sum(numbers) / len(numbers)


@mcp.tool()
def calculate_total(numbers: list[float]) -> float:
    """Calculate the sum of a list of numbers."""

    return sum(numbers)


@mcp.tool()
def calculate_percentage_change(
    old_value: float,
    new_value: float
) -> float:
    """Calculate the percentage change between two values."""

    if old_value == 0:
        raise ValueError("The initial value cannot be zero.")

    return ((new_value - old_value) / old_value) * 100

# Register Stellar blockchain tools

mcp.tool()(get_stellar_account)
mcp.tool()(get_stellar_balances)
mcp.tool()(get_stellar_transactions)

if __name__ == "__main__":
    try:
        mcp.run(transport="stdio")
    except KeyboardInterrupt:
        pass