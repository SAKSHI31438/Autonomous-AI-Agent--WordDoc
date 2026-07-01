from fastapi import FastAPI, HTTPException

from app.agent import run_agent
from app.models import AgentRequest, AgentResponse

app = FastAPI(
    title="Autonomous AI Agent",
    version="1.0.0",
    description="AI Agent Assignment"
)


@app.get("/")
def health_check():
    return {
        "status": "running",
        "message": "Autonomous AI Agent is running."
    }


@app.post(
    "/agent",
    response_model=AgentResponse
)
def execute_agent(request: AgentRequest):

    try:

        result = run_agent(
            request.request
        )

        return result

    except Exception as e:

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )