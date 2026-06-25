def create_citations(docs):

    citations = []

    for doc in docs:

        if isinstance(doc, dict):

            citations.append(
                doc.get(
                    "source",
                    "Unknown"
                )
            )

    return list(
        set(citations)
    )

