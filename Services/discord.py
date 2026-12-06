from typing import Any

import httpx

from Core.config import Settings
from Services.upstream import UpstreamService


class DiscordService:
    def __init__(self, client: httpx.AsyncClient, settings: Settings) -> None:
        self._upstream = UpstreamService(client)
        self._settings = settings

    async def get_build(self) -> Any:
        url = str(self._settings.discord_build_url) if self._settings.discord_build_url else None
        return await self._upstream.get_json("discord_build", url)

    async def get_scraped(self) -> Any:
        url = str(self._settings.discord_scraped_url) if self._settings.discord_scraped_url else None
        return await self._upstream.get_json("discord_scraped", url)
