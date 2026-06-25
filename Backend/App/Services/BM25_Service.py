from rank_bm25 import BM25Okapi

bm25_indexes = {}


def build_bm25(
        username,
        chunks
):

    tokenized_docs = [
        chunk["text"].split()
        for chunk in chunks
    ]

    bm25_indexes[username] = {
        "documents": chunks,
        "index": BM25Okapi(
            tokenized_docs
        )
    }


def search_bm25(
        username,
        query,
        top_k=10
):

    if username not in bm25_indexes:
        return []

    index_data = bm25_indexes[
        username
    ]

    bm25 = index_data["index"]

    documents = index_data[
        "documents"
    ]

    scores = bm25.get_scores(
        query.split()
    )

    ranked = sorted(
        zip(documents, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [
        doc
        for doc, _
        in ranked[:top_k]
    ]