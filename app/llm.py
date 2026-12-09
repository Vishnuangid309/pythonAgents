from langchain_openai import ChatOpenAI
from app.config import settings


def get_llm(model_name):
    llm = ChatOpenAI(
        base_url= settings.openrouter_base_url,
        api_key=settings.openrouter_api_key,
        model=model_name,
        temperature=0,
    )
    return llm