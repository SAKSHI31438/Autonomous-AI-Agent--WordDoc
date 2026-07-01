from app.llm import generate_response
from app.prompts import REFLECTION_PROMPT


def review_document(user_request: str,
                    document: str) -> str:
    """
    Reviews generated document.
    """

    prompt = REFLECTION_PROMPT.format(
        request=user_request,
        document=document
    )

    return generate_response(prompt)