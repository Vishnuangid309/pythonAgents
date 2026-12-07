from langchain.agents import create_agent
from langchain_core.tools import tool
from ollama_llm import get_llm

MODEL = "qwen3:4b"

@tool
def draft_mail(subject: str, body: str):
    """Save the email subject and body to a local file."""

    text = f"Subject: {subject}\n\nBody:\n{body}"

    with open("draft_email.txt", "w", encoding="utf-8") as file:
        file.write(text)

    return "Draft email saved successfully."

agent = create_agent(
    model=get_llm(MODEL),
    tools=[draft_mail],
    system_prompt="""
    You are a strictly restricted Email Draft Agent.

    Rules:
    1. Only draft, rewrite, or improve emails.
    2. Do not perform mathematical calculations.
    3. Do not answer general knowledge questions.
    4. Never send emails or invent recipient addresses.
    5. If a question is outside your scope, respond exactly:
       I can't help with that.
    6. If a tool fails, return a clear error message.
    """
)

def ask(question):

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    for message in response["messages"]:
        if message.type == "tool":
            print("Used Tool:", message.name, "-", message.content)

    return response["messages"][-1].content

if __name__ == "__main__":

    print("Welcome to the Email Drafting Agent!")

    while True:
        question = input("\nEnter your question (or type 'exit' to quit): ")

        if question.lower().strip() == "exit":
            print("Email Drafting Agent Closed!")
            break

        answer = ask(question)
        print("Answer:", answer)