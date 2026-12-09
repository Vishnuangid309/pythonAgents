from langchain.agents import create_agent
from langchain_core.tools import tool
from app.config import settings
from app.agents.base import ask as base_ask
from app.llm import get_llm
from langgraph.checkpoint.memory import InMemorySaver

MODEL = settings.email_model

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
    """,
    checkpointer=InMemorySaver()
)

def ask(question: str, conversation_id: str) -> str:
    return base_ask(agent, question, conversation_id)