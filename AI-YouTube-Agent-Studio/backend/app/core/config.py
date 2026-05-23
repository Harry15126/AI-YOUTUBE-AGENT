import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI-YouTube-Agent-Studio"
    MODEL_NAME: str = "gemma4:31b-cloud"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    RUN_MODE: str = os.getenv("RUN_MODE", "local")  # "local" or "demo"

settings = Settings()
