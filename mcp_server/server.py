import logging

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.tools import Tool

from src.tools.search_tool import search_tool

# Set up logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Get tools
tools = [Tool.from_function(fn=search_tool, name="search_tool")]


# Create and run the MCP server
mcp = FastMCP(name="MCP Server", tools=tools)
mcp.run(transport="streamable-http")
