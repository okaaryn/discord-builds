from typing import Any

import httpx

from Core.config import Settings
from Services.upstream import UpstreamService


class BrowserService:
    def __init__(self, client: httpx.AsyncClient, settings: Settings) -> None:
        self._upstream = UpstreamService(client)
        self._settings = settings

    async def get_browsers(self) -> Any:
        url = str(self._settings.browsers_url) if self._settings.browsers_url else None
        return await self._upstream.get_json("browsers", url)
