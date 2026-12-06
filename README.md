# Discord Build API

A modular FastAPI service that exposes a versioned API and proxies upstream
JSON endpoints. By default, all three endpoints use Sockets; each URL can be
overridden independently to use other providers without changing route logic.

## Requirements

- Python 3.10+

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

The default upstreams are `https://api.sockets.lol/discord/build`,
`https://api.sockets.lol/discord/scraped`, and
`https://api.sockets.lol/browsers`. Override `DISCORD_BUILD_URL`,
`DISCORD_SCRAPED_URL`, and `BROWSERS_URL` in `.env` independently to use other
providers. The API passes through upstream JSON without assuming a payload
schema.

## Run

```powershell
uvicorn main:app --reload
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.
The home page at `http://127.0.0.1:8000/` lists the available API routes.

## Endpoints

| Endpoint | Description |
| --- | --- |
| `GET /v1/discord/build` | Proxies the configured Discord build JSON |
| `GET /v1/discord/scraped` | Proxies the configured scraped Discord JSON |
| `GET /v1/browsers` | Proxies the configured browser JSON |
| `GET /v1/health` | Liveness check |
| `GET /v1/status` | Reports which upstream URLs are configured |

If an upstream URL is explicitly unset, its endpoint returns HTTP 503.
Unreachable upstreams, non-success upstream responses, and invalid JSON return
HTTP 502 with a JSON `detail`. Health and status do not make upstream requests.

## Tests

```powershell
pytest
```
