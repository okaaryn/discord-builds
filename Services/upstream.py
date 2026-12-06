import logging
from typing import Any

import httpx

from Core.exceptions import UpstreamError, UpstreamNotConfigured

logger = logging.getLogger(__name__)


class UpstreamService:
    def __init__(self, client: httpx.AsyncClient) -> None:
        self._client = client

    async def get_json(self, endpoint: str, url: str | None) -> Any:
        if url is None:
            raise UpstreamNotConfigured(endpoint)

        try:
            response = await self._client.get(url)
            response.raise_for_status()
        except httpx.TimeoutException as exc:
            logger.warning("Upstream request timed out for %s", endpoint)
            raise UpstreamError(f"Upstream request timed out for '{endpoint}'") from exc
        except httpx.HTTPStatusError as exc:
            logger.warning(
                "Upstream returned HTTP %s for %s",
                exc.response.status_code,
                endpoint,
            )
            raise UpstreamError(
                f"Upstream returned HTTP {exc.response.status_code} for '{endpoint}'"
            ) from exc
        except httpx.RequestError as exc:
            logger.warning("Upstream request failed for %s: %s", endpoint, exc)
            raise UpstreamError(f"Unable to reach upstream for '{endpoint}'") from exc

        try:
            return response.json()
        except ValueError as exc:
            logger.warning("Upstream returned invalid JSON for %s", endpoint)
            raise UpstreamError(f"Upstream returned invalid JSON for '{endpoint}'") from exc
