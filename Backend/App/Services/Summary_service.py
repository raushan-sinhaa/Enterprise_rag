from Services.Mistral_service import (
    ask_mistral
)


def summarize_document(
        document_text
):
    prompt = f"""
    Analyze the document and return ONLY valid JSON.

    {{
      "executive_summary": "",
      "skills": [],
      "technologies": [],
      "certifications": [],
      "experience": [],
      "key_points": []
    }}

    Document:
    {document_text}
    """

    return ask_mistral(
        prompt
    )