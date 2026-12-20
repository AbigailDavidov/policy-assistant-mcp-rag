"""Read-only policy tools served over MCP stdio."""

from mcp.server.fastmcp import FastMCP

from retrieval import POLICIES, search

mcp = FastMCP("Synthetic Policy Assistant")


@mcp.tool()
def search_policies(query: str, limit: int = 2, expand_graph: bool = False) -> list[dict]:
    """Find synthetic policy sections. Optionally follow explicit policy references."""
    return search(query, limit, expand_graph)


@mcp.tool()
def get_policy_section(section_id: str) -> dict:
    """Fetch a synthetic policy section using one of the IDs returned by search."""
    section_id = section_id.strip().upper()
    if section_id not in POLICIES:
        raise ValueError(f"Unknown policy section: {section_id}")
    return POLICIES[section_id]


if __name__ == "__main__":
    mcp.run(transport="stdio")
