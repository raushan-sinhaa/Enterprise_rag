from Services.Vector_store import (
    collection
)

from Services.Embeddings import (
    create_embedding
)

from Services.BM25_Service import (
    search_bm25
)

from Services.Reranker import (
    rerank
)

from Services.QueryExpansion_service import (
    expand_query,
    generate_hypothetical_answer
)


def search(
        query,
        username
):

    expanded_query = expand_query(
        query
    )

    hyde_answer = (
        generate_hypothetical_answer(
            query
        )
    )

    search_text = f"""
    {query}

    {expanded_query}

    {hyde_answer}
    """

    query_embedding = (
        create_embedding(
            search_text
        )
    )

    dense_results = (
        collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=10,
            where={
                "owner": username
            },
            include=[
                "documents",
                "metadatas"
            ]
        )
    )

    dense_docs = (
        dense_results[
            "documents"
        ][0]
    )

    dense_metadata = (
        dense_results[
            "metadatas"
        ][0]
    )

    vector_chunks = []

    for doc, meta in zip(
            dense_docs,
            dense_metadata
    ):

        vector_chunks.append(
            {
                "text": doc,
                "source": meta[
                    "source"
                ],
                "chunk_id": meta[
                    "chunk_id"
                ]
            }
        )

    bm25_chunks = search_bm25(
        username,
        query,
        top_k=10
    )

    all_chunks = (
        vector_chunks +
        bm25_chunks
    )

    seen = set()

    merged_chunks = []

    for chunk in all_chunks:

        text = chunk["text"]

        if text not in seen:

            seen.add(text)

            merged_chunks.append(
                chunk
            )

    reranked_chunks = rerank(
        query,
        merged_chunks,
        top_k=5
    )

    sources = list(
        set(
            [
                chunk["source"]
                for chunk
                in reranked_chunks
            ]
        )
    )

    return {
        "chunks":
            reranked_chunks,
        "sources":
            sources
    }


'''
# when i use ChromaDb  Store then i use these codes

from Services.Vector_store import collection
from Services.Embeddings import create_embedding

def search(query):

    query_embedding = create_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    return results["documents"][0]
'''

'''
# when i use numpy array in vector store


from Services.Embeddings import create_embedding
from Services.Vector_store import retrieve

def search(query):

    query_embedding = create_embedding(
        query
    )

    return retrieve(
        query_embedding
    )
'''
