import httpx
from fastapi.testclient import TestClient

from Core.config import Settings
from main import create_app


def make_client(monkeypatch, settings: Settings, handler):
    original_async_client = httpx.AsyncClient

    def mocked_async_client(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(handler)
        return original_async_client(*args, **kwargs)

    monkeypatch.setattr("Core.client.httpx.AsyncClient", mocked_async_client)
    return TestClient(create_app(settings))


def test_health_and_status(monkeypatch):
    settings = Settings(
        discord_build_url="https://build.example/data",
        discord_scraped_url=None,
        browsers_url="https://browser.example/versions",
    )
    client = make_client(monkeypatch, settings, lambda request: httpx.Response(200))

    with client:
        assert client.get("/v1/health").json() == {"status": "ok"}
        assert client.get("/v1/status").json() == {
            "status": "ok",
            "upstreams": {
                "discord_build": True,
                "discord_scraped": False,
                "browsers": True,
            },
        }


def test_home_page_lists_get_routes(monkeypatch):
    client = make_client(monkeypatch, Settings(), lambda request: httpx.Response(200))

    with client:
        response = client.get("/")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    for path in (
        "/v1/discord/build",
        "/v1/discord/scraped",
        "/v1/browsers",
        "/v1/health",
        "/v1/status",
    ):
        assert f'href="{path}"' in response.text


def test_discord_build_proxies_json_from_configured_provider(monkeypatch):
    payload = {"build_number": 123}
    requested_urls = []

    def handler(request):
        requested_urls.append(str(request.url))
        return httpx.Response(200, json=payload)

    settings = Settings(discord_build_url="https://provider.example/build")
    client = make_client(monkeypatch, settings, handler)

    with client:
        response = client.get("/v1/discord/build")

    assert response.status_code == 200
    assert response.json() == payload
    assert requested_urls == ["https://provider.example/build"]


def test_unconfigured_upstream_returns_service_unavailable(monkeypatch):
    client = make_client(
        monkeypatch,
        Settings(discord_build_url=None),
        lambda request: httpx.Response(200),
    )

    with client:
        response = client.get("/v1/discord/build")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Upstream URL for 'discord_build' is not configured"
    }


def test_upstream_error_is_reported_as_bad_gateway(monkeypatch):
    client = make_client(
        monkeypatch,
        Settings(browsers_url="https://browser.example/versions"),
        lambda request: httpx.Response(503),
    )

    with client:
        response = client.get("/v1/browsers")

    assert response.status_code == 502
    assert response.json() == {
        "detail": "Upstream returned HTTP 503 for 'browsers'"
    }


def test_default_upstream_urls_use_sockets():
    settings = Settings()

    assert str(settings.discord_build_url) == "https://api.sockets.lol/discord/build"
    assert str(settings.discord_scraped_url) == "https://api.sockets.lol/discord/scraped"
    assert str(settings.browsers_url) == "https://api.sockets.lol/browsers"


def test_empty_environment_url_disables_upstream(monkeypatch):
    monkeypatch.setenv("DISCORD_BUILD_URL", "")

    assert Settings(_env_file=None).discord_build_url is None
