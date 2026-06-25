from Services.Mistral_service import ask_mistral


def compare_documents(
        doc1_text,
        doc2_text
):

    prompt = f"""
    Compare these documents.

    Document 1:
    {doc1_text}

    Document 2:
    {doc2_text}

    Provide:

    1. Similarities
    2. Differences
    3. Missing Skills
    4. Recommendations
    5. Match Score (0-100)

    Return structured output.
    """

    return ask_mistral(prompt)