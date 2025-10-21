import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings and configuration"""
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    # LLM Configuration
    openrouter_api_key: Optional[str] = None
    default_model: str = "openai/gpt-3.5-turbo"
    
    # Ollama Configuration (for local models)
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama2"
    
    # Use local model by default if OpenRouter key not provided
    use_local_model: bool = True
    
    # Vector Store Configuration
    vector_store_path: str = "./data/vector_store"
    upload_dir: str = "./data/uploads"
    
    # Application Settings
    max_upload_size: int = 10485760  # 10MB
    chunk_size: int = 1000
    chunk_overlap: int = 200
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

# Create necessary directories
os.makedirs(settings.vector_store_path, exist_ok=True)
os.makedirs(settings.upload_dir, exist_ok=True)
