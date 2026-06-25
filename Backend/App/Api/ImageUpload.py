from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from Services.Auth_service import (
    get_current_user
)

from Utils.OCR import (
    extract_text_from_image
)

from Utils.Chunking import split_text

from Services.Embeddings import (
    create_embedding
)

from Services.Vector_store import (
    save_chunks
)


router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.post("/upload-image")
async def upload_image(
        file: UploadFile = File(...),
        token: str = Depends(oauth2_scheme)
):

    path = f"Uploads/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_image(
        path
    )

    chunks = split_text(text)

    embeddings = []

    for chunk in chunks:

        embeddings.append(
            create_embedding(chunk)
        )

    username = get_current_user(token)

    save_chunks(
        chunks,
        embeddings,
        file.filename,
        username
    )

    return {
        "filename": file.filename,
        "chunks": len(chunks)
    }




