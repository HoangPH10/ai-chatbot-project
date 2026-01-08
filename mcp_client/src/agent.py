import logging

from langchain.agents import create_agent
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class Agent:
    def __init__(self, server_host: str, server_port: int, transport_protocol: str):
        self.__server_host = server_host
        self.__server_port = server_port
        self.__transport_protocol = transport_protocol

    async def initialize_agent(self, system_prompt: str):
        # Initialize the MCP client
        mcp_client = MultiServerMCPClient(
            dict(
                agent_tools=dict(url=f"{self.__server_host}:{self.__server_port}/mcp"),
                transport=self.__transport_protocol,
            )
        )
        logger.info("Initialized MCP client.")

        # Get tools from MCP server
        tools = await mcp_client.get_tools()
        logger.info(f"Retrieved {len(tools)} tools from MCP server.")

        # Get LLM
        try:
            llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro", temperature=0.0)
        except Exception:
            # Fallback if 2.5 Pro is not available
            llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.0)
        logger.info(f"llm = {llm}")

        # Create the agent
        self.agent = create_agent(model=llm, tools=tools, system_prompt=system_prompt)
        logger.info("Agent created successfully.")

    async def response(
        self,
        query: str,
        chat_history: list = [],
        start_marker: str = "",
        end_marker: str = "",
    ):
        yield "\n\n 🔍 PROCESSING (Reasoning/Action/Observation):"

        initial_state = dict(messages=[HumanMessage(content=query)])

        final_output = ""

        response_stream = self.agent.astream(input=initial_state, stream_mode="values")

        step_count = 0

        async for chunk in response_stream:
            step_count += 1

            latest_message = chunk["messages"][-1]

            if isinstance(latest_message, AIMessage) and latest_message.tool_calls:
                yield f"\n\n --- STEP {step_count}: Thinking/Action ---"
                yield "\n\n  🤖 Agent decides to call tool(s)... "
                for tool_call in latest_message.tool_calls:
                    yield f"\n\n  > Tool Call: {tool_call['name']}({tool_call['args']})"
            elif isinstance(latest_message, ToolMessage):
                yield f"\n\n --- STEP {step_count}: Observation ---"
                yield f"\n\n  🛠️ Tool Output: {latest_message.content[:1000]} ..."

            elif (
                isinstance(latest_message, AIMessage) and not latest_message.tool_calls
            ):
                final_output = latest_message.content
                yield f"\n\n --- STEP {step_count}: Final Answer ---"
                yield f"\n\n {final_output}"
                yield "\n\n  🎉 Output Generated."
            else:
                yield f"\n\n latest_message = {latest_message}"

        answer = (
            final_output if isinstance(final_output, str) else final_output[0]["text"]
        )

        yield f"\n\n {start_marker}"
        yield f"\n\n {answer}"
        yield f"\n\n {end_marker}"
