import os
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


def _split_csv(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


class Settings:
    app_name = "Research Trend Mapper API"
    version = "1.0.0"
    port = int(os.getenv("PORT", os.getenv("BACKEND_PORT", "8000")))
    cors_origins = _split_csv(os.getenv("CORS_ORIGINS", "*"))
    mongodb_uri = os.getenv("MONGODB_URI", "")
    mongodb_database = os.getenv("MONGODB_DATABASE", "research_lens")


@lru_cache
def get_settings() -> Settings:
    return Settings()
