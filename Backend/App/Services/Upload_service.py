from Utils.Pdf_loader import load_pdf

from Utils.Chunking import split_text

from Services.Embeddings import (
    create_embedding
)

from Services.Vector_store import (
    save_chunks
)

from Services.BM25_Service import (
    build_bm25
)

from Services.Document_service import (
    save_document
)


async def process_upload(
        file,
        username,
        db
):

    path = (
        f"Uploads/{file.filename}"
    )

    with open(path, "wb") as f:

        f.write(
            await file.read()
        )

    text = load_pdf(path)

    chunks = split_text(text)

    embeddings = []

    for chunk in chunks:

        embeddings.append(
            create_embedding(chunk)
        )

    save_chunks(
        chunks,
        embeddings,
        file.filename,
        username
    )

    bm25_chunks = []

    for i, chunk in enumerate(
            chunks
    ):

        bm25_chunks.append(
            {
                "text": chunk,
                "source": file.filename,
                "chunk_id": i
            }
        )

    build_bm25(
        username,
        bm25_chunks
    )

    save_document(
        db,
        file.filename,
        username,
        len(chunks)
    )

    return {
        "filename":
            file.filename,
        "owner":
            username,
        "chunks":
            len(chunks)
    }

