from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str


class ServiceStatusResponse(BaseModel):
    status: str
    upstreams: dict[str, bool]


class ErrorResponse(BaseModel):
    detail: str
