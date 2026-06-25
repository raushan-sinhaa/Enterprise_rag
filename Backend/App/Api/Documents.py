from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from Services.Database import get_db
from Models.Document import Document

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

# -------------------------
# GET ALL DOCUMENTS
# -------------------------
@router.get("/")
def get_documents(db: Session = Depends(get_db)):
    docs = db.query(Document).all()
    return docs


# -------------------------
# GET DOCUMENT BY ID
# -------------------------
@router.get("/{document_id}")
def get_document(document_id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == document_id).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    return doc


# -------------------------
# DELETE DOCUMENT
# -------------------------
@router.delete("/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == document_id).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    db.delete(doc)
    db.commit()

    return {"message": "Document deleted successfully"}


# -------------------------
# DOCUMENT STATS
# -------------------------
@router.get("/stats/summary")
def document_stats(db: Session = Depends(get_db)):
    total_docs = db.query(Document).count()

    total_chunks = db.query(Document.chunk_count).all()
    total_chunks_sum = sum([c[0] for c in total_chunks])

    return {
        "total_documents": total_docs,
        "total_chunks": total_chunks_sum
    }