from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends
)

from fastapi.security import (
    OAuth2PasswordBearer
)

from sqlalchemy.orm import Session

from Services.Auth_service import (
    get_current_user
)

from Services.Database import (
    get_db
)

from Services.Upload_service import (
    process_upload
)


router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)


@router.post("/upload")
async def upload_pdf(
        file: UploadFile = File(...),
        token: str = Depends(
            oauth2_scheme
        ),
        db: Session = Depends(
            get_db
        )
):

    username = get_current_user(
        token
    )

    if not file.filename.lower().endswith(
            ".pdf"
    ):

        return {
            "error":
                "Only PDF files are supported"
        }

    return await process_upload(
        file,
        username,
        db
    )

