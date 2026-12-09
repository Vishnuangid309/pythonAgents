import uuid
import logging

from app.routers.agents import AGENTS

logging.basicConfig(level=logging.INFO)


def main():

    print("Welcome to AI Agent Assistant!")
    print("Available agents:", ", ".join(AGENTS.keys()))
    print("Type 'exit' to quit.")

    # Generate a unique conversation ID
    conversation_id = str(uuid.uuid4())

    while True:

        agent_name = input("\nEnter agent name: ").lower().strip()

        if agent_name == "exit":
            break

        if agent_name not in AGENTS:
            print("Invalid agent selected.")
            continue

        question = input(
            f"Enter your question for the {agent_name} agent: "
        ).strip()

        if question.lower() == "exit":
            break

        if not question:
            print("Please enter a question.")
            continue

        if question.lower() == "new chat":
            conversation_id = str(uuid.uuid4())
            print("New conversation started.")
            continue

        try:

            answer = AGENTS[agent_name](
                question,
                conversation_id
            )

            print(f"Answer from {agent_name} agent:", answer)

        except Exception:
            logging.exception("Agent execution failed")
            print("Unable to process your request.")

    print("AI Agent Assistant Closed!")


if __name__ == "__main__":
    main()