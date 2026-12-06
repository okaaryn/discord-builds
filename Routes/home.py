from html import escape

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["home"])


@router.get("/", response_class=HTMLResponse, include_in_schema=False)
async def home(request: Request) -> HTMLResponse:
    openapi_paths = request.app.openapi()["paths"]
    route_links = []

    for path, operations in sorted(openapi_paths.items()):
        operation = operations.get("get")
        if operation is None:
            continue

        escaped_path = escape(path, quote=True)
        route_links.append(
            f'<li><a href="{escaped_path}"><code>GET {escape(path)}</code></a>'
            f' — {escape(operation["summary"])}</li>'
        )

    app_name = escape(request.app.title)
    routes_html = "\n".join(route_links)
    content = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{app_name} routes</title>
  </head>
  <body>
    <main>
      <h1>{app_name}</h1>
      <p>Available API routes:</p>
      <ul>
        {routes_html}
      </ul>
      <p><a href="/docs">Interactive API docs</a></p>
    </main>
  </body>
</html>"""
    return HTMLResponse(content=content)
