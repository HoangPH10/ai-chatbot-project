import logging

import streamlit as st

from config import config
from src.agent import Agent
from src.prompt import SYSTEM_PROMPT

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def response_generator(
    question: str,
    start_marker: str = "",
    end_marker: str = "",
):
    agent = Agent(**config.mcp_client_config)
    await agent.initialize_agent(system_prompt=SYSTEM_PROMPT)

    generator = agent.response(
        query=question,
        start_marker=start_marker,
        end_marker=end_marker,
    )

    async for chunk in generator:
        yield chunk


st.title("AI Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(name=message["role"]):
        st.markdown(body=message["content"])

# Accept user input
prompt = st.chat_input("What is up?")

if prompt:
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message in chat message container
    with st.chat_message(name="user"):
        st.markdown(body=prompt)

    start_marker, end_marker = (
        "<<< FINAL_ANSWER_START >>>",
        "<<< FINAL_ANSWER_END >>>",
    )

    # Display assistant response in chat message container
    with st.chat_message(name="assistant"):
        with st.spinner(text="Thinking ... ", show_time=True):
            response = st.write_stream(
                stream=response_generator(
                    question=prompt, start_marker=start_marker, end_marker=end_marker
                )
            )

    # Extract answer
    try:
        start_index = response.index(start_marker) + len(start_marker)
        end_index = response.index(end_marker)
        response = response[start_index:end_index].strip()
    except Exception:
        response = response

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
