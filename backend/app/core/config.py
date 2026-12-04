from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    sqladmin_username: str = "admin"
    sqladmin_password: str = "admin"
    sqladmin_secret_key: str = "insecure-secret-key-change-in-production"
    jwt_secret: str = "insecure-jwt-secret-change-in-production"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
    ]

    # AI / Ollama settings (S5-03 / S5-05 / S5-10)
    ai_provider: str = "ollama"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2:3b"
    ollama_timeout_seconds: float = 90.0

    class Config:
        env_file = ".env"
        extra = "allow"


settings = Settings()
