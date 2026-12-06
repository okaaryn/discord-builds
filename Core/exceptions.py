class UpstreamError(Exception):
    def __init__(self, message: str, status_code: int = 502) -> None:
        super().__init__(message)
        self.status_code = status_code


class UpstreamNotConfigured(UpstreamError):
    def __init__(self, endpoint: str) -> None:
        super().__init__(f"Upstream URL for '{endpoint}' is not configured", 503)
