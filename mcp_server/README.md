# MCP Server - Azure AI Search & OpenAI

This is a Model Context Protocol (MCP) server that provides hybrid search capabilities using Azure AI Search and Azure OpenAI services. The server exposes a search tool that performs semantic search by combining vector embeddings with traditional text search.

## Overview

The MCP server provides:
- **Hybrid Search Tool**: Combines Azure AI Search with Azure OpenAI embeddings for semantic search
- **Vector Embeddings**: Uses Azure OpenAI to generate embeddings for queries
- **Filtering Support**: Allows filtering search results by model name
- **FastMCP Integration**: Built on the FastMCP framework with streamable HTTP transport

## Architecture

The server consists of:
- `server.py`: Main MCP server entry point
- `config.py`: Configuration management with environment variables
- `src/tools/search_tool.py`: Search tool implementation
- `src/services/azure_ai_search.py`: Azure AI Search service wrapper
- `src/services/azure_openai.py`: Azure OpenAI service wrapper

## Prerequisites

- Python 3.14 or higher
- Azure OpenAI account with API access
- Azure AI Search service with a configured index
- Environment variables configured (see Configuration section)

## Installation

### 1. Clone or navigate to the project directory

```bash
cd /ai-chatbot-project/mcp_server
```

### 2. Install dependencies

Using `uv` (recommended):
```bash
uv pip install -e .
```

Or using pip:
```bash
pip install -e .
```

## Configuration

### 1. Create a `.env` file

Create a `.env` file in the `mcp_server` directory with the following variables:

```env
# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_KEY=your-api-key
AZURE_OPENAPI_VERSION=2024-02-15-preview
EMBEDDING_ENGINE=text-embedding-ada-002

# Azure AI Search Configuration
AZURE_AI_SEARCH_ENDPOINT=https://your-search-service.search.windows.net
AZURE_AI_SEARCH_KEY=your-search-api-key
AZURE_AI_SEARCH_INDEX_NAME=your-index-name
AZURE_AI_SEARCH_TOP_K=5
```

### 2. Configuration Parameters

| Parameter | Description | Required |
|-----------|-------------|----------|
| `AZURE_OPENAI_ENDPOINT` | Your Azure OpenAI service endpoint | Yes |
| `AZURE_OPENAI_KEY` | Azure OpenAI API key | Yes |
| `AZURE_OPENAPI_VERSION` | API version to use | Yes |
| `EMBEDDING_ENGINE` | Embedding model deployment name | Yes |
| `AZURE_AI_SEARCH_ENDPOINT` | Azure AI Search service endpoint | Yes |
| `AZURE_AI_SEARCH_KEY` | Azure AI Search API key | Yes |
| `AZURE_AI_SEARCH_INDEX_NAME` | Name of the search index | Yes |
| `AZURE_AI_SEARCH_TOP_K` | Number of top results to return | No (default: 5) |

## Running the Server

### Basic Usage

Run the server using Python:

```bash
python server.py
```

The server will start with streamable HTTP transport and expose the search tool via the MCP protocol.

### Using with MCP CLI

You can also run the server using the MCP CLI:

```bash
mcp run server.py
```

### Development Mode

For development with auto-reload:

```bash
python -m mcp.server.fastmcp server:mcp --reload
```

## Available Tools

### `search_tool`

Performs hybrid search combining vector similarity and text search.

**Parameters:**
- `question` (str, required): The search query
- `filter_model` (str, optional): Filter results by model name

**Returns:**
- List of search results with relevant fields from your Azure AI Search index

**Example:**
```python
results = search_tool(
    question="what are the technical specs for this model?",
    filter_model="MODEL_NAME"
)
```

## Project Structure

```
mcp_server/
├── server.py                      # Main MCP server entry point
├── config.py                      # Configuration management
├── pyproject.toml                 # Project dependencies
├── README.md                      # This file
├── .env                          # Environment variables (create this)
└── src/
    ├── services/
    │   ├── __init__.py
    │   ├── azure_ai_search.py    # Azure AI Search service
    │   └── azure_openai.py       # Azure OpenAI service
    └── tools/
        ├── search_tool.py        # Search tool implementation
        └── vars.py               # Tool variables/constants
```


## Integration

This MCP server is designed to work with MCP clients. See the `mcp_client` directory for a reference implementation of how to consume this server.

## Development

### Adding New Tools

1. Create a new tool function in `src/tools/`
2. Import and register it in `server.py`
3. Add required services in `src/services/` if needed

### Modifying Search Behavior

- Edit `src/tools/search_tool.py` to modify search logic
- Edit `src/services/azure_ai_search.py` to change search parameters
- Update `ELIMINATED_SEARCH_FIELDS` in `src/tools/vars.py` to control returned fields

## License

[Add your license information here]

## Support

For issues or questions, please [add your support contact information].
