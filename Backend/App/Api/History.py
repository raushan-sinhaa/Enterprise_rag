from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from fastapi.security import OAuth2PasswordBearer

from Services.Auth_service import (
    get_current_user
)

from Services.Database import (
    get_db
)

from Services.History_service import (
    get_history
)

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/login"
)


@router.get("/history")
def history(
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

    rows = get_history(
        db,
        username
    )

    return rows

