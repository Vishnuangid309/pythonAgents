from langchain.agents import create_agent
from langchain_core.tools import tool
from llm import get_llm

MODEL = "openrouter/free"


@tool
def add(a: float, b: float):
    """Add two numbers."""
    return a + b


@tool
def subtract(a: float, b: float):
    """Subtract two numbers."""
    return a - b


@tool
def multiply(a: float, b: float):
    """Multiply two numbers."""
    return a * b


@tool
def divide(a: float, b: float):
    """Divide two numbers."""
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


agent = create_agent(
    model=get_llm(MODEL),
    tools=[add, subtract, multiply, divide],
    system_prompt="""
    You are a strictly restricted Calculator Agent.

    Rules:
    1. Only answer mathematical and calculation-related questions.
    2. Always use the available tools for calculations.
    3. Do not draft emails, write code, or answer general questions.
    4. If a question is outside your scope, respond exactly:
       I can't help with that.
    5. If a tool fails, return a clear error message.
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

    print("Welcome to the Calculator Agent!")

    while True:
        question = input("\nEnter your question (or type 'exit' to quit): ")

        if question.lower().strip() == "exit":
            print("Calculator Agent Closed!")
            break

        answer = ask(question)
        print("Answer:", answer)