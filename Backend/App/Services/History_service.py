from sqlalchemy.orm import Session

from Models.ChatHistory import (
    ChatHistory
)


def save_chat(
        db: Session,
        username,
        question,
        answer
):

    row = ChatHistory(
        username=username,
        question=question,
        answer=answer
    )

    db.add(row)

    db.commit()


def get_history(
        db: Session,
        username
):

    return (
        db.query(ChatHistory)
        .filter(
            ChatHistory.username
            == username
        )
        .all()
    )

