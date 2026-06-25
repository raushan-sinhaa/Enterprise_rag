from Services.Vector_store import (
    get_user_documents,
    get_document_chunks
)


def gather_all_context(username):

    documents = get_user_documents(
        username
    )

    context_chunks = []

    for doc in documents:

        chunks = get_document_chunks(
            doc,
            username
        )

        for chunk in chunks:

            context_chunks.append({
                "source": doc,
                "text": chunk
            })

    return context_chunks