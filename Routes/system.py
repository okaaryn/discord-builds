from fastapi import APIRouter, Request

from Schemas.responses import HealthResponse, ServiceStatusResponse

router = APIRouter(tags=["system"])


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get("/status", response_model=ServiceStatusResponse)
async def status(request: Request) -> ServiceStatusResponse:
    settings = request.app.state.settings
    return ServiceStatusResponse(
        status="ok",
        upstreams={
            "discord_build": settings.discord_build_url is not None,
            "discord_scraped": settings.discord_scraped_url is not None,
            "browsers": settings.browsers_url is not None,
        },
    )
