from typing import Any

from fastapi import APIRouter, Request

from Services.browsers import BrowserService

router = APIRouter(tags=["browsers"])


@router.get("/browsers")
async def get_browsers(request: Request) -> Any:
    service = BrowserService(request.app.state.http_client, request.app.state.settings)
    return await service.get_browsers()
