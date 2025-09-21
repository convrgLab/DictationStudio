"""Configuration management for Dictation Studio API."""

import os
from typing import List, Optional

from pydantic_settings import BaseSettings
from pydantic import Field, ConfigDict


class Settings(BaseSettings):
    """Application settings."""
    
    # App
    app_name: str = Field(default="DictationStudio", env="APP_NAME")
    env: str = Field(default="dev", env="ENV")
    secret_key: str = Field(default="change-me", env="SECRET_KEY")
    api_key: Optional[str] = Field(default=None, env="API_KEY")
    
    # CORS
    cors_origins: str = Field(default="http://localhost:3000,http://localhost:3001,http://localhost:3002,http://localhost:3003", env="CORS_ORIGINS")
    
    # Database
    database_url: str = Field(default="sqlite:///./dictation_studio.db", env="DATABASE_URL")
    
    # Storage
    storage_dir: str = Field(default="./storage", env="STORAGE_DIR")
    audio_dir: str = Field(default="./storage/audio", env="AUDIO_DIR")
    doc_export_dir: str = Field(default="./storage/exports", env="DOC_EXPORT_DIR")
    
    # LLM (Ollama)
    ollama_url: str = Field(default="http://localhost:11434", env="OLLAMA_URL")
    llm_model: str = Field(default="llama3.2", env="LLM_MODEL")
    llm_temperature: float = Field(default=0.2, env="LLM_TEMPERATURE")
    llm_max_tokens: int = Field(default=768, env="LLM_MAX_TOKENS")
    
    # STT
    stt_backend: str = Field(default="whisper_cpp", env="STT_BACKEND")
    whisper_cpp_bin: str = Field(default="./bin/whisper.cpp", env="WHISPER_CPP_BIN")
    whisper_cpp_model: str = Field(default="./models/ggml-base.bin", env="WHISPER_CPP_MODEL")
    faster_whisper_model: str = Field(default="base", env="FASTER_WHISPER_MODEL")
    faster_whisper_device: str = Field(default="auto", env="FASTER_WHISPER_DEVICE")
    faster_whisper_compute_type: str = Field(default="auto", env="FASTER_WHISPER_COMPUTE_TYPE")
    
    # Uploads
    max_upload_mb: int = Field(default=200, env="MAX_UPLOAD_MB")
    
    # Rate limit
    rate_limit_per_min: int = Field(default=120, env="RATE_LIMIT_PER_MIN")
    
    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=False
    )
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Convert CORS origins string to list."""
        return [origin.strip() for origin in self.cors_origins.split(",")]


# Global settings instance
settings = Settings()
