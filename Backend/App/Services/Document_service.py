from sqlalchemy.orm import Session

from Models.Document import Document


def save_document(
        db: Session,
        filename: str,
        owner: str,
        chunk_count: int
):

    document = Document(
        filename=filename,
        owner=owner,
        chunk_count=chunk_count
    )

    db.add(document)

    db.commit()

    db.refresh(document)

    return document


def get_user_documents(
        db: Session,
        owner: str
):

    return (
        db.query(Document)
        .filter(
            Document.owner == owner
        )
        .all()
    )


def delete_document_record(
        db: Session,
        document_id: int
):

    document = (
        db.query(Document)
        .filter(
            Document.id == document_id
        )
        .first()
    )

    if not document:
        return False

    db.delete(document)

    db.commit()

    return True

