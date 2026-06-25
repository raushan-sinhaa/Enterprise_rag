from Services.Mistral_service import ask_mistral


def plan(question):

    prompt = f"""
    Classify this question:

    Categories:
    - summary
    - comparison
    - retrieval
    - analytical

    Question:
    {question}

    Return only category.
    """

    return ask_mistral(prompt)
