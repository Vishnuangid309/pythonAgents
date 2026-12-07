import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm(model_name):
    llm = ChatOllama(
        base_url="http://localhost:11434",
        model=model_name,
        temperature=0,
        reasoning=False
    )
    return llm