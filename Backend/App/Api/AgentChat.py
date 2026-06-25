from fastapi import APIRouter
from fastapi import Depends

from pydantic import BaseModel

from fastapi.security import OAuth2PasswordBearer

from Services.Auth_service import (
    get_current_user
)

from Services.Agentic_RAG import (
    agent
)

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/login"
)


class AgentRequest(BaseModel):
    question: str


@router.post("/agent-chat")
def agent_chat(
        request: AgentRequest,
        token: str = Depends(
            oauth2_scheme
        )
):

    username = get_current_user(
        token
    )

    result = agent.invoke({
        "question":
            request.question,
        "username":
            username
    })

    return {
        "answer":
            result["answer"]
    }