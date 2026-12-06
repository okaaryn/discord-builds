from typing import Any

from fastapi import APIRouter, Request

from Services.discord import DiscordService

router = APIRouter(prefix="/discord", tags=["discord"])


@router.get("/build")
async def get_discord_build(request: Request) -> Any:
    service = DiscordService(request.app.state.http_client, request.app.state.settings)
    return await service.get_build()


@router.get("/scraped")
async def get_discord_scraped(request: Request) -> Any:
    service = DiscordService(request.app.state.http_client, request.app.state.settings)
    return await service.get_scraped()
