from pydantic import BaseModel, Field


class AgentRequest(BaseModel):

    request: str = Field(

        ...,

        min_length=10,

        max_length=1000,

        description="Natural language request"

    )


class AgentResponse(BaseModel):

    status: str

    plan: list

    execution_log: list

    review: str

    document_path: str