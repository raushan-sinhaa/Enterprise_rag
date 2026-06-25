from sqlalchemy import (
    Column,
    Integer,
    String,
    Text
)

from Services.Database import Base


class ChatHistory(Base):

    __tablename__ = "chat_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String
    )

    question = Column(
        Text
    )

    answer = Column(
        Text
    )

