from functools import lru_cache

from pydantic import AnyHttpUrl, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_parse_none_str="",
        extra="ignore",
    )

    app_name: str = "Discord Build API"
    app_version: str = "1.0.0"
    request_timeout_seconds: float = Field(default=10.0, gt=0)

    discord_build_url: AnyHttpUrl | None = "https://api.sockets.lol/discord/build"
    discord_scraped_url: AnyHttpUrl | None = "https://api.sockets.lol/discord/scraped"
    browsers_url: AnyHttpUrl | None = "https://api.sockets.lol/browsers"


@lru_cache
def get_settings() -> Settings:
    return Settings()
