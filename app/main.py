import logging
from fastapi import FastAPI
from app.routers import pages, agents

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="AI Agent Chatbot")

app.include_router(pages.router)
app.include_router(agents.router)