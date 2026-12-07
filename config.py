"""
Application configuration via environment variables.
All secrets stay server-side — never sent to the frontend.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=("backend/.env", ".env"), env_file_encoding="utf-8", extra="ignore")

    # Database
    database_url: str = "sqlite+aiosqlite:///./krishipulse_demo.db"

    # xAI / Grok — server-side only, never exposed to frontend
    xai_api_key: str = ""
    xai_base_url: str = "https://api.x.ai/v1"
    xai_voice_model: str = "grok-2-vision-1212"

    # Groq API — server-side Whisper ASR
    groq_api_key: str = ""
    groq_base_url: str = "https://api.groq.com/openai/v1"

    # Google Earth Engine
    gee_service_account: str = ""
    gee_key_file: str = "gee_key.json"

    # CORS
    allowed_origins: list[str] = ["http://localhost:5173", "http://localhost:4173", "http://localhost:3000"]

    # Demo / Dev
    demo_mode: bool = True

    # File uploads
    upload_dir: str = "./uploads"

    # SMS/IVR (optional)
    sms_provider: str = "stub"
    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_from_number: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
