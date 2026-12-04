from fastmcp import FastMCP

from .tools.contacts import register_contacts_tools

mcp = FastMCP("ContactMCPServer")

register_contacts_tools(mcp)
