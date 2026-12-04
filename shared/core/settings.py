import os

from dotenv import load_dotenv

load_dotenv()


class Environments:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")

    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")

    MODEL_PROVIDER: str = os.getenv("MODEL_PROVIDER", "")
    MODEL: str = os.getenv("MODEL", "")

    STT_MODEL_PROVIDER: str = os.getenv("STT_MODEL_PROVIDER", "")
    STT_MODEL: str = os.getenv("STT_MODEL", "")


envs = Environments()
