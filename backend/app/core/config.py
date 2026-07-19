from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_ENV: str

    DATABASE_URL: str

    GROQ_API_KEY: str | None = None
    MISTRAL_API_KEY: str | None = None
    NVIDIA_API_KEY: str | None = None
    OPENAI_API_KEY: str | None = None

    DEMO_USER_EMAIL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()