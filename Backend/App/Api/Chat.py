from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from sqlalchemy.orm import Session
from Services.Auth_service import get_current_user
from Services.Memory_service import (
    save_message,
    get_history
)
from Services.Database import get_db
from Services.History_service import save_chat
from Graph.Agentic_RAG import agent


router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(
        request: ChatRequest,
        token: str = Depends(
            oauth2_scheme
        ),
        db: Session = Depends(
            get_db
        )
):

    # Current User
    username = get_current_user(
        token
    )

    # Save User Message
    save_message(
        username,
        "user",
        request.question
    )

    # Run Agentic Workflow
    result = agent.invoke(
        {
            "question": request.question,
            "username": username
        }
    )

    answer = result.get(
        "answer",
        "No answer generated."
    )

    docs = result.get(
        "docs",
        []
    )

    citations = result.get(
        "citations",
        []
    )

    plan = result.get(
        "plan",
        ""
    )

    # Save Chat To PostgreSQL
    save_chat(
        db,
        username,
        request.question,
        answer
    )

    # Save Assistant Memory
    save_message(
        username,
        "assistant",
        answer
    )

    return {
        "question": request.question,
        "answer": answer,
        "plan": plan,
        "citations": citations,
        "chunks_used": len(
            docs
        ),
        "memory_messages": len(
            get_history(
                username
            )
        )
    }




