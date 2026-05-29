from fastapi import APIRouter
from pydantic import BaseModel
from backend.agents.agent_service import run_agents

router = APIRouter()


class AgentRequest(BaseModel):
    patient_symptoms: str


@router.post("/consult")
def consult(request: AgentRequest):
    return run_agents(request.patient_symptoms)
