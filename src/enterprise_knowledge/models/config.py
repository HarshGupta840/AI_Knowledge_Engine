from pydantic_settings import BaseSettings, SettingsConfigDict

class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8",extra="ignore")
    MODEL_NAME: str
    DEBUG: bool=True
    API_KEY: str="" 
    CHUNK_SIZE: int=500
    CHUNK_OVERLAP: int=50
    TOP_K: int=5
    DATABASE_URL: str=""
    USE_OPENROUTER_MODEL:int
    OPENROUTER_API_KEY:str=""
    OPENROUTER_MODEL_NAME:str=""
    OPENROUTER_BASE_URL:str=""

settings = Config()