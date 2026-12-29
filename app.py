import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage

from agent import build_graph, run_agent

load_dotenv()

st.set_page_config(
    page_title="Mac AI Desktop Agent",
    page_icon="🖥️",
    layout="centered"
)

st.title("🖥️ Mac AI Desktop Agent")
st.caption("Ask questions or request approved actions on your Mac.")

if "conversation" not in st.session_state:
    st.session_state.conversation = []

if "graph" not in st.session_state:
    try:
        st.session_state.graph = build_graph()
    except Exception as exc:
        st.error(str(exc))
        st.stop()

with st.sidebar:
    st.subheader("Agent status")
    st.success("Agent ready")
    st.caption("Normal messages → LLM")
    st.caption("Mac actions → approved Zsh tools")
    st.caption("File creation is limited to ~/Desktop/AI_Agent_Workspace")
    if st.button("Clear conversation"):
        st.session_state.conversation = []
        st.rerun()

    st.divider()
    st.subheader("Example requests")
    st.markdown(
        "- Explain LangGraph\n"
        "- Open Safari\n"
        "- Open Calculator\n"
        "- Check Python version\n"
        "- Create a folder called Projects\n"
        "- Speak: Hello from my Mac"
    )

for message in st.session_state.conversation:
    if isinstance(message, HumanMessage):
        role = "user"
    elif isinstance(message, AIMessage):
        role = "assistant"
    else:
        continue

    with st.chat_message(role):
        if isinstance(message.content, str):
            st.markdown(message.content)
        else:
            st.write(message.content)

prompt = st.chat_input("Type a message or Mac command...")

if prompt:
    st.session_state.conversation.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking / executing approved action..."):
            try:
                result = run_agent(
                    st.session_state.graph,
                    st.session_state.conversation
                )
                st.session_state.conversation = result["messages"]
                answer = st.session_state.conversation[-1].content
                if isinstance(answer, str):
                    st.markdown(answer)
                else:
                    st.write(answer)
            except Exception as exc:
                st.error(str(exc))
