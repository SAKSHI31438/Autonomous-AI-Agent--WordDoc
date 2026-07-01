import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """
    Reads configuration values from the .env file.
    """

    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")

    MODEL_NAME: str = "llama-3.3-70b-versatile"

    OUTPUT_FOLDER: str = "output"


settings = Settings()