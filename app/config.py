from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    openrouter_api_key: str
    openrouter_base_url: str = "https://openrouter.ai/api/v1/"
    calculator_model: str = "openrouter/free"
    email_model: str = "openrouter/free"

settings = Settings()