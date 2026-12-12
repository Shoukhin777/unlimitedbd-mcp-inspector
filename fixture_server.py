# Created and owned by Shoukhin.
from typing import Any
from mcp.server import MCPServer
from mcp.types import ToolAnnotations
mcp=MCPServer("synthetic-inspector-fixture")
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True,destructiveHint=False))
def demo_status(limit:int=5)->dict[str,Any]:
    """A synthetic tool which must not be invoked during inspection."""
    raise RuntimeError("inspection must not invoke tools")
if __name__=="__main__":mcp.run(transport="stdio")
