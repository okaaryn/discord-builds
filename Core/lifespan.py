from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from Core.client import create_http_client
from Core.config import Settings


def create_lifespan(settings: Settings):
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.settings = settings
        async with create_http_client(settings) as client:
            app.state.http_client = client
            yield

    return lifespan
