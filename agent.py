
import os
from typing import Annotated, TypedDict

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import AnyMessage, SystemMessage

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from tools import tools



load_dotenv()




SYSTEM_PROMPT = """
You are an intelligent Mac Desktop AI Agent.

RULES:
FILE OPERATIONS:
- Use only run_zsh for all file and folder operations.
- Do not use separate file creation tools.
- Respect the exact location specified by the user.
- Use touch for creating files.
- Use mkdir for creating directories.
- Never claim an operation succeeded without checking its result.
1. Normal messages and questions:
   Answer directly using the LLM.

2. Create Desktop folder:
   Use create_desktop_folder.

3. Create Desktop file:
   Use create_desktop_file.

4. Open Mac applications:
   Use run_zsh.

5. Open Desktop:
   Use run_zsh with open ~/Desktop.

6. Open agent workspace:
   Use run_zsh with open ~/Desktop/AI_Agent_Workspace.

7. Check Python version:
   Use run_zsh.

8. Speak a message:
   Use run_zsh with the say command.

9. Never claim success without tool confirmation.

10. Never invent execution results.
"""

class AgentState(TypedDict):

    messages: Annotated[
        list[AnyMessage],
        add_messages
    ]


def build_graph():

    if not os.getenv("OPENAI_API_KEY"):

        raise RuntimeError(
            "OPENAI_API_KEY is missing. "
            "Add it to your .env file."
        )

    model_name = os.getenv(
        "OPENAI_MODEL",
        "gpt-4.1-mini"
    )


    llm = ChatOpenAI(
        model=model_name,
        temperature=0
    )


    llm_with_tools = llm.bind_tools(tools)

    

    def chatbot(state: AgentState):

        response = llm_with_tools.invoke(
            state["messages"]
        )

        return {
            "messages": [response]
        }

  

    builder = StateGraph(AgentState)


    builder.add_node(
        "chatbot",
        chatbot
    )

    builder.add_node(
        "tools",
        ToolNode(tools)
    )

 
    builder.add_edge(
        START,
        "chatbot"
    )


    builder.add_conditional_edges(
        "chatbot",
        tools_condition,
        {
            "tools": "tools",
            "__end__": END
        }
    )

 
    builder.add_edge(
        "tools",
        "chatbot"
    )


    graph = builder.compile()

    return graph



def run_agent(graph, conversation):

    messages = list(conversation)

    if (
        not messages
        or not isinstance(messages[0], SystemMessage)
    ):

        messages.insert(
            0,
            SystemMessage(content=SYSTEM_PROMPT)
        )

    return graph.invoke({
        "messages": messages
    })
