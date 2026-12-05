import os
from dataclasses import dataclass, field


class ConfigError(Exception):
    pass


@dataclass
class Settings:
    HOST: str = "127.0.0.1"
    PORT: int = 8002
    URL_PREFIX: str = "/api/v1"
    GEMINI_FAKE: bool = field(default_factory=lambda: os.getenv("GEMINI_FAKE", "true") == "true")
    # Gemini (text + Live voice). Models are never hard-coded in services.
    GEMINI_TEXT_MODEL: str = os.getenv("GEMINI_TEXT_MODEL", "gemini-2.5-flash")
    GEMINI_LIVE_MODEL: str = os.getenv("GEMINI_LIVE_MODEL", "gemini-live-model-name")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")  # [SECRET] never commit
    # Database: "mock" = in-memory; "firestore" = Cloud Firestore (not wired in this sample)
    DB_BACKEND: str = os.getenv("DB_BACKEND", "mock")
    FIRESTORE_PROJECT: str = os.getenv("FIRESTORE_PROJECT", "your-gcp-project")
    FIRESTORE_DATABASE: str = os.getenv("FIRESTORE_DATABASE", "(default)")
    # Graph: "mock" = in-memory; "spanner" = Cloud Spanner Graph (not wired in this sample)
    GRAPH_BACKEND: str = os.getenv("GRAPH_BACKEND", "mock")
    SPANNER_INSTANCE: str = os.getenv("SPANNER_INSTANCE", "your-instance")
    SPANNER_DATABASE: str = os.getenv("SPANNER_DATABASE", "your-database")
    # Google Maps Platform: server key for geocoding, browser key (referrer-restricted) for the map
    GOOGLE_MAPS_API_KEY: str = os.getenv("GOOGLE_MAPS_API_KEY", "")
    GOOGLE_MAPS_BROWSER_KEY: str = os.getenv("GOOGLE_MAPS_BROWSER_KEY", "")
    CORS_ORIGINS: list = field(default_factory=lambda: os.getenv("CORS_ORIGINS", "http://localhost:5174").split(","))


def get_settings() -> Settings:
    return Settings()
