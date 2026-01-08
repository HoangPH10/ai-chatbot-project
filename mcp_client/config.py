import os

from dotenv import load_dotenv

load_dotenv(".env")


class Config:
    """Base configuration class"""

    # MCP Server settings
    mcp_server_config = dict(
        server_host=os.getenv("MCP_SERVER_HOST"),
        server_port=os.getenv("MCP_SERVER_PORT"),
        transport_protocol=os.getenv("MCP_TRANSPORT_PROTOCOL"),
    )


config = Config()
