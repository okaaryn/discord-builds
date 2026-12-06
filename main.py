from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from Core.config import Settings, get_settings
from Core.exceptions import UpstreamError
from Core.lifespan import create_lifespan
from Core.logging import configure_logging
from Routes import browsers, discord, home, system
from Schemas.responses import ErrorResponse


def create_app(settings: Settings | None = None) -> FastAPI:
    configure_logging()
    app_settings = settings or get_settings()

    app = FastAPI(
        title=app_settings.app_name,
        version=app_settings.app_version,
        lifespan=create_lifespan(app_settings),
    )
    app.include_router(home.router)
    app.include_router(discord.router, prefix="/v1")
    app.include_router(browsers.router, prefix="/v1")
    app.include_router(system.router, prefix="/v1")

    @app.exception_handler(UpstreamError)
    async def handle_upstream_error(
        request: Request,
        exc: UpstreamError,
    ) -> JSONResponse:
        del request
        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(detail=str(exc)).model_dump(),
        )

    return app


app = create_app()
