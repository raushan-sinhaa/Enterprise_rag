from Services.Mistral_service import ask_mistral

# Query expansion

def expand_query(query):

    prompt = f"""
    Expand the user's question into a more detailed search query.

    Question:
    {query}

    Expanded Query:
    """

    return ask_mistral(prompt)


# HyDE code Hypothetical Document Embeddings

def generate_hypothetical_answer(
        query
):

    prompt = f"""
    Write a short hypothetical answer.

    Question:
    {query}

    Answer:
    """

    return ask_mistral(prompt)