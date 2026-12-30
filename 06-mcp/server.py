"""A minimal MCP server with one tool."""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("study-helper")


@mcp.tool()
def cgpa(grade_points: list[float], credit_hours: list[int]) -> float:
    """Return the weighted grade point average."""
    total = sum(g * c for g, c in zip(grade_points, credit_hours))
    return round(total / sum(credit_hours), 2)


if __name__ == "__main__":
    mcp.run()
