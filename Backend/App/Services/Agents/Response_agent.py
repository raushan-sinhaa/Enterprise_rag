from Services.Mistral_service import (
    ask_mistral
)

def generate_answer(
        question,
        context
):

    prompt = f"""
Answer using context only.

Context:
{context}

Question:
{question}
"""

    return ask_mistral(prompt)

