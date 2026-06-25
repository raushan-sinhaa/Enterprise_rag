from fastapi import APIRouter
from fastapi import Depends

from fastapi.security import (
    OAuth2PasswordBearer
)

from pydantic import BaseModel

from Services.Auth_service import (
    get_current_user
)

from Services.MultiDocument_service import (
    gather_all_context
)

from Services.Mistral_service import (
    ask_mistral
)

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

class QueryRequest(BaseModel):
    question: str


@router.post("/ask-all")
def ask_all(
        request: QueryRequest,
        token: str = Depends(
            oauth2_scheme
        )
):

    username = get_current_user(
        token
    )

    chunks = gather_all_context(
        username
    )

    context = ""

    for chunk in chunks:

        context += (
            f"\n[Source: {chunk['source']}]\n"
        )

        context += chunk["text"]

    prompt = f"""
Answer using ALL uploaded documents.

Context:
{context}

Question:
{request.question}
"""

    answer = ask_mistral(
        prompt
    )

    return {
        "answer": answer
    }


