import os
from typing import Optional
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database
    mongo_uri: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    database_name: str = os.getenv("DATABASE_NAME", "farm_ecommerce")

    # JWT
    jwt_secret_key: str = os.getenv("JWT_SECRET_KEY", "your-secret-key")
    jwt_algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

    # Extra fields for compatibility
    secret_key: str = os.getenv("SECRET_KEY", "your-secret-key")
    jwt_refresh_token_expire_days: int = int(os.getenv("JWT_REFRESH_TOKEN_EXPIRE_DAYS", "7"))
    base_url: str = os.getenv("BASE_URL", "http://localhost:8000")

    # Upload
    upload_dir: str = os.getenv("UPLOAD_DIR", "uploads")
    max_file_size: int = int(os.getenv("MAX_FILE_SIZE", "5242880"))  # 5MB

    # CORS
    cors_origins: str = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000")

    # Email (optionnel)
    smtp_host: Optional[str] = os.getenv("SMTP_HOST")
    smtp_port: Optional[int] = os.getenv("SMTP_PORT")
    smtp_user: Optional[str] = os.getenv("SMTP_USER")
    smtp_password: Optional[str] = os.getenv("SMTP_PASSWORD")

    model_config = dict(extra="allow")

def get_settings() -> Settings:
    """
    Retourne la configuration de l'application
    """
    return Settings()

# Instance globale de configuration
settings = get_settings()