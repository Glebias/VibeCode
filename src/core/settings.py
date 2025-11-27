from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    sqlite_db_url: str = "sqlite+aiosqlite:///./data.db"
    debug: bool = False

    api_key: str
    base_url: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    def __init__(self) -> None:
        super().__init__()
        Path("./db").mkdir(exist_ok=True)
