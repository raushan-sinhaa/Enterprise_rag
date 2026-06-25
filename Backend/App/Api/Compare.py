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

from Services.Compare_service import (
    compare_documents
)

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


class CompareRequest(
    BaseModel
):
    document1: str
    document2: str


@router.post("/compare")
def compare(
        request: CompareRequest,
        token: str = Depends(
            oauth2_scheme
        )
):

    try:

        username = get_current_user(
            token
        )

        print("USER:", username)

        doc1 = get_document_chunks(
            request.document1,
            username
        )

        print("DOC1 CHUNKS:", len(doc1))

        doc2 = get_document_chunks(
            request.document2,
            username
        )

        print("DOC2 CHUNKS:", len(doc2))

        doc1_text = "\n".join(doc1)

        doc2_text = "\n".join(doc2)

        result = compare_documents(
            doc1_text,
            doc2_text
        )

        return {
            "document1": request.document1,
            "document2": request.document2,
            "analysis": result
        }

    except Exception as e:

        print("COMPARE ERROR:", str(e))

        return {
            "error": str(e)
        }





