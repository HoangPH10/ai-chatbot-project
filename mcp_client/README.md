# MCP Client - AI Chatbot with LangChain

This is a Model Context Protocol (MCP) client that provides an interactive AI chatbot interface using Streamlit. The client connects to an MCP server to access search tools and uses Google Generative AI (Gemini) models via LangChain to provide intelligent responses.

## Overview

The MCP client provides:
- **Streamlit Web Interface**: Interactive chat interface for user interactions
- **LangChain Agent**: Intelligent agent that can use tools from the MCP server
- **Google Gemini Integration**: Powered by Google's Gemini-2.5-Pro or Gemini-1.5-Flash models
- **MCP Server Integration**: Connects to MCP server to access search and other tools
- **Streaming Responses**: Real-time streaming of agent reasoning and responses

## Architecture

The client consists of:
- `app.py`: Main Streamlit application and UI logic
- `config.py`: Configuration management with environment variables
- `src/agent.py`: LangChain agent implementation with MCP tool integration
- `src/prompt.py`: System prompts and agent instructions

## Prerequisites

- Python 3.14 or higher
- Running MCP server (see `mcp_server` directory)
- Google AI API key (for Gemini models)
- Environment variables configured (see Configuration section)

## Installation

### 1. Navigate to the project directory

```bash
cd /ai-chatbot-project/mcp_client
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

Create a `.env` file in the `mcp_client` directory with the following variables:

```env
# MCP Server Configuration
MCP_SERVER_HOST=http://localhost
MCP_SERVER_PORT=8000
MCP_TRANSPORT_PROTOCOL=streamable-http

# Google AI Configuration
GOOGLE_API_KEY=your-google-api-key
```

### 2. Configuration Parameters

| Parameter | Description | Required | Default |
|-----------|-------------|----------|---------|
| `MCP_SERVER_HOST` | MCP server host URL | Yes | - |
| `MCP_SERVER_PORT` | MCP server port number | Yes | - |
| `MCP_TRANSPORT_PROTOCOL` | Transport protocol (sse/stdio) | Yes | - |
| `GOOGLE_API_KEY` | Google AI API key for Gemini models | Yes | - |

### 3. Getting a Google AI API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key and add it to your `.env` file

## Running the Application

### 1. Start the MCP Server

First, ensure the MCP server is running. In a separate terminal:

```bash
cd /home/rag_projects/ai-chatbot-project/mcp_server
python server.py
```

### 2. Start the Streamlit Client

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`.

### Alternative: Run with custom port

```bash
streamlit run app.py --server.port 8080
```


## Using the Chatbot

1. **Access the Interface**: Open your browser to the Streamlit URL (typically `http://localhost:8501`)
2. **Ask Questions**: Type your question in the chat input box at the bottom
3. **View Reasoning**: The chatbot displays its reasoning process, including:
   - 🤖 **Agent Thinking**: What tools the agent decides to use
   - 🛠️ **Tool Execution**: Results from tool calls (e.g., search results)
   - 🎉 **Final Answer**: The synthesized response
4. **Chat History**: Previous messages are preserved in the session
5. **New Conversation**: Refresh the page to start a new conversation

## How It Works

### Agent Workflow

```
User Question
    ↓
Agent Receives Query
    ↓
Agent Analyzes Question
    ↓
[If needed] Call MCP Tools
    ↓
MCP Server Executes Search
    ↓
Agent Receives Results
    ↓
Agent Synthesizes Answer
    ↓
Stream Response to User
```

### Example Interaction

**User**: "what are the technical specs for this model PQX-555?"

**Agent Processing**:
1. 🔍 **Thinking/Action**: Agent decides to call `search_tool`
2. 🛠️ **Tool Output**: Receives search results from MCP server
3. 🎉 **Final Answer**: Synthesizes information into a clear response



## Project Structure

```
mcp_client/
├── app.py                        # Main Streamlit application
├── config.py                     # Configuration management
├── pyproject.toml                # Project dependencies
├── README.md                     # This file
├── .env                         # Environment variables (create this)
└── src/
    ├── agent.py                 # LangChain agent implementation
    └── prompt.py                # System prompts and instructions
```

## Features

### 🎯 Key Features

1. **Interactive Chat Interface**: User-friendly Streamlit-based web UI
2. **Intelligent Agent**: LangChain agent with tool-calling capabilities
3. **Real-time Streaming**: See the agent's reasoning process in real-time
4. **Tool Integration**: Seamlessly integrates with MCP server tools
5. **Chat History**: Maintains conversation context within a session
6. **Error Handling**: Graceful fallback between Gemini models

### 🔧 Technical Features

- Asynchronous processing for responsive UI
- Streaming responses with visual feedback
- Automatic tool discovery from MCP server
- Context-aware conversations
- Configurable response markers for parsing

## Troubleshooting

### Common Issues

1. **Cannot connect to MCP server**
   - Ensure the MCP server is running: `python server.py` in the `mcp_server` directory
   - Verify `MCP_SERVER_HOST` and `MCP_SERVER_PORT` in `.env`
   - Check that the server is accessible at the configured URL

2. **Google API Key errors**
   - Verify your `GOOGLE_API_KEY` is correct in `.env`
   - Check your API key has not exceeded quota limits
   - Ensure your Google Cloud project has the Generative AI API enabled

3. **Import errors**
   - Run `uv pip install -e .` to ensure all dependencies are installed
   - Check Python version: `python --version` (should be 3.14+)

4. **Streamlit not starting**
   - Check if port 8501 is already in use
   - Try running on a different port: `streamlit run app.py --server.port 8080`

5. **Agent not using tools**
   - Verify the MCP server has tools registered
   - Check the system prompt in [src/prompt.py](src/prompt.py)
   - Review agent logs for error messages


### Integration with Other Tools

The agent can integrate with additional MCP servers or tools:

```python
# In src/agent.py, modify MultiServerMCPClient initialization
mcp_client = MultiServerMCPClient({
    "agent_tools": {
        "url": f"{self.__server_host}:{self.__server_port}/mcp",
        "transport": self.__transport_protocol,
    },
    "additional_tools": {
        "url": "http://localhost:9000/mcp",
        "transport": "sse",
    }
})
```

### Adding New Features

1. **Add a new tool integration**: Modify [src/agent.py](src/agent.py) to connect to additional MCP servers
2. **Customize UI elements**: Edit [app.py](app.py) to add new Streamlit components
3. **Modify agent behavior**: Update [src/prompt.py](src/prompt.py) with new instructions

## Security Considerations

- **API Keys**: Never commit `.env` file to version control
- **HTTPS**: Use HTTPS in production for secure communication
- **Authentication**: Consider adding user authentication for production deployments
- **Rate Limiting**: Implement rate limiting to prevent API quota exhaustion
- **Input Validation**: Validate user inputs before processing

## Related Projects

- **MCP Server**: See `../mcp_server/README.md` for the backend server documentation
- **Documentation**: See `../docs/` for architecture diagrams and additional documentation

## Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [Google AI Studio](https://makersuite.google.com/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## License

[Add your license information here]

## Support

For issues or questions, please [add your support contact information].
