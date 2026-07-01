from groq import Groq

from app.config import settings


client = Groq(api_key=settings.GROQ_API_KEY)


def generate_response(prompt: str) -> str:
    """
    Sends a prompt to Groq and returns the response text.
    """

    try:

        response = client.chat.completions.create(

            model=settings.MODEL_NAME,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.3

        )

        return response.choices[0].message.content.strip()

    except Exception as e:

        raise Exception(f"LLM Error : {str(e)}")