from fastapi import APIRouter , HTTPException
from app.agents import calculator , email
from app.schemas import AgentRequest, AgentResponse
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/agents")
AGENTS ={
    "calculator": calculator.ask,
    "email": email.ask
}

@router.post("/{agent_name}", response_model=AgentResponse)

def run_agent(agent_name : str , body: AgentRequest):
    if agent_name not in AGENTS:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_name}' not found. Please choose from: {', '.join(AGENTS.keys())}")

    question = body.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Please enter a question.")

    try:
        answer = AGENTS[agent_name](body.question, body.conversation_id)
        return {"answer": answer}

    except Exception as e:
        logger.error(f"Error while processing the request with {agent_name} agent: {e}")
        raise HTTPException(status_code=500, detail=f"An error occurred while processing the request with the {agent_name} agent.")