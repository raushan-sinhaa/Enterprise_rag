from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime
)

from datetime import datetime

from Services.Database import Base


class Document(Base):

    __tablename__ = "documents"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    filename = Column(
        String,
        nullable=False
    )

    owner = Column(
        String,
        nullable=False
    )

    upload_date = Column(
        DateTime,
        default=datetime.utcnow
    )

    chunk_count = Column(
        Integer,
        default=0
    )

