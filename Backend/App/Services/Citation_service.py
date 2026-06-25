def build_citations(chunks):

    citations = []

    seen = set()

    for chunk in chunks:

        key = (
            chunk["source"],
            chunk["chunk_id"]
        )

        if key not in seen:

            seen.add(key)

            citations.append({
                "source": chunk["source"],
                "chunk_id": chunk["chunk_id"]
            })

    return citations


