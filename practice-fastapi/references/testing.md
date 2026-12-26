# FastAPI testing

Grounded on 2026-12-12.

Read this when the task writes or repairs tests. `TestClient` versus `AsyncClient` choice, `LifespanManager`, and settings overrides stay in `SKILL.md`.

## Test tools

Keep the docs layout of `app/main.py` beside `app/test_main.py` and run `uv run pytest`. <https://fastapi.tiangolo.com/advanced/testing-lifespan/>

Override a lifespan dependency with a fixed offline client. Set the override before entering the `TestClient` block and remove it after, so later tests keep the real dependency. <https://fastapi.tiangolo.com/advanced/testing-lifespan/>

```python
from fastapi.testclient import TestClient
from httpx2 import AsyncClient, MockTransport, Request, Response

from .main import app, github_client


def github_response(request: Request):
    assert request.url.path == "/repos/fastapi/fastapi/releases/latest"
    return Response(200, json={"tag_name": "1.2.3", "body": "Added CSV export."})


async def override_github_client():
    async with AsyncClient(
        base_url="https://api.github.com", transport=MockTransport(github_response)
    ) as client:
        yield client


def test_version():
    app.dependency_overrides[github_client] = override_github_client
    try:
        with TestClient(app) as client:
            response = client.get("/version")
        assert response.status_code == 200
        assert "1.2.3" in response.text
    finally:
        del app.dependency_overrides[github_client]
```

## Test smells specific to this stack

| Smell | Why it fails | Fix | Source |
|---|---|---|---|
| Override set inside the `with TestClient(app)` block | Startup already bound the real lifespan client | Set `app.dependency_overrides` before the block | <https://fastapi.tiangolo.com/advanced/testing-lifespan/> |
| Real network calls in tests | External API downtime or rate limits flake the suite | Serve a fixed release through `MockTransport` | <https://fastapi.tiangolo.com/advanced/testing-lifespan/> |
| Override leaking into later tests | A later test silently uses the mock client | `del` the override in `finally` after the block | <https://fastapi.tiangolo.com/advanced/testing-lifespan/> |
| Test package missing `__init__.py` | The test cannot import the app in the docs layout | Add an empty `__init__.py` beside `main.py` and `test_main.py` | <https://fastapi.tiangolo.com/advanced/testing-lifespan/> |

## Sources

- Lifespan override order, `MockTransport` fixed response, and `uv run pytest`: <https://fastapi.tiangolo.com/advanced/testing-lifespan/>
- Docs layout of app and test files: `practice-fastapi/references/versions-and-sources.md`
