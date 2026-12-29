from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage

from agent import build_graph, run_agent

def main():
    load_dotenv()
    graph = build_graph()
    conversation = []

    print("\n======================================")
    print("        MAC AI DESKTOP AGENT")
    print("======================================")
    print("Normal questions go directly to the LLM.")
    print("Mac actions use approved Zsh tools.")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_text = input("You: ").strip()
            if user_text.lower() in {"exit", "quit", "stop"}:
                print("Agent stopped.")
                break
            if not user_text:
                continue

            conversation.append(HumanMessage(content=user_text))
            result = run_agent(graph, conversation)
            conversation = result["messages"]

            last_message = conversation[-1]
            print(f"\nAI: {last_message.content}\n")

        except KeyboardInterrupt:
            print("\nAgent stopped.")
            break
        except Exception as exc:
            print(f"\nError: {exc}\n")

if __name__ == "__main__":
    main()
