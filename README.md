# AI Chatbot Project

This project is a modular AI chatbot system built on the Model Context Protocol (MCP). It consists of two main components:

- **MCP Client**: An interactive AI chatbot interface using Streamlit and LangChain, powered by Google Gemini models.
- **MCP Server**: A backend service providing hybrid semantic search using Azure AI Search and Azure OpenAI.

## Features

- Streamlit web interface for chat interactions
- LangChain agent with tool integration
- Google Gemini model support (Gemini-2.5-Pro, Gemini-1.5-Flash)
- Real-time streaming of agent reasoning and responses
- Hybrid semantic search (vector + keyword) via Azure AI Search and OpenAI embeddings
- Filtering and advanced search capabilities

## Architecture
![Architecture](./docs/architecture.png)

## Prerequisites
- Azure OpenAI account and API access
- Azure AI Search service with index
- Google AI API key (for Gemini models)
- Properly configured environment variables

## Installation

### MCP Client
Follow by /mcp_client/README.md

### MCP Server
Follow by /mcp_server/README.md


## Configuration

Set environment variables for API keys and service endpoints as described in each component’s README.

## License

[Specify your license here]