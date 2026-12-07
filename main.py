from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from email_agent import ask as email_ask
from calculator_agent import ask as calculator_ask

import uvicorn


app = FastAPI()

templates = Jinja2Templates(directory="templates")


# Request body model
class AgentRequest(BaseModel):
    question: str


# Open frontend
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"answer": ""}
    )


# Email Agent API
@app.post("/api/email")
def email(data: AgentRequest):

    if not data.question.strip():
        return {"answer": "Please enter a question."}

    try:
        answer = email_ask(data.question)
        return {"answer": answer}

    except Exception as e:
        print("Email Agent Error:", e)
        return {
            "answer": "An error occurred while processing the request."
        }


# Calculator Agent API
@app.post("/api/calculator")
def calculator(data: AgentRequest):

    if not data.question.strip():
        return {"answer": "Please enter a question."}

    try:
        answer = calculator_ask(data.question)
        return {"answer": answer}

    except Exception as e:
        print("Calculator Agent Error:", e)
        return {
            "answer": "An error occurred while processing the request."
        }


# Handle frontend submission
@app.post("/", response_class=HTMLResponse)
def submit_question(
    request: Request,
    agent: str = Form("calculator"),
    question: str = Form("")
):

    if not question.strip():
        answer = "Please enter a question."

    else:
        try:
            if agent == "calculator":
                answer = calculator_ask(question)

            elif agent == "email":
                answer = email_ask(question)

            else:
                answer = "Invalid agent selected."

        except Exception as e:
            print("Agent Error:", e)
            answer = "Unable to process your request."

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "answer": answer,
            "question": question,
            "agent": agent
        }
    )


# Start server
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)