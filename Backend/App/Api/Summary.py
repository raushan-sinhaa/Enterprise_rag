from fastapi import APIRouter
from fastapi import Depends

from pydantic import BaseModel

from fastapi.security import OAuth2PasswordBearer

from Services.Auth_service import (
    get_current_user
)

from Services.Vector_store import (
    get_document_chunks
)

from Services.Summary_service import (
    summarize_document
)



router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


class SummaryRequest(BaseModel):
    filename: str


@router.post("/summarize")
def summarize(
        request: SummaryRequest,
        token: str = Depends(
            oauth2_scheme
        )
):

    username = get_current_user(
        token
    )

    chunks = get_document_chunks(
        request.filename,
        username
    )

    if not chunks:

        return {
            "error":
                "Document not found"
        }

    document_text = "\n".join(
        chunks
    )

    summary = summarize_document(
        document_text
    )

    return {
        "filename":
            request.filename,

        "summary":
            summary,

        "chunks_analyzed":
            len(chunks)
    }


