from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    PROJECT_NAME: str = "ResearchGPT API"

    VERSION: str = "1.0.0"

    DATA_DIR: Path = Path("data")

    UPLOAD_DIR: Path = DATA_DIR / "uploads"

    FAISS_DIR: Path = DATA_DIR / "faiss"

    DATABASE_PATH: Path = DATA_DIR / "researchgpt.db"

    OLLAMA_MODEL: str = "qwen3.5:0.8b"
    GROQ_API_KEY:str = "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"
    GROQ_MODEL:str="llama-3.1-8b-instant"

settings = Settings()

settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

settings.FAISS_DIR.mkdir(parents=True, exist_ok=True)