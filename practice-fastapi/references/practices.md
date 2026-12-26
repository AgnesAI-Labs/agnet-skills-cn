# FastAPI practices

Grounded on 2026-12-12.

These pairings apply when reviewing FastAPI code or designing routers, uploads, and middleware. Dependency forms, lifespan setup, body caps, and auth picks stay in `SKILL.md`.

## Router, upload, and middleware pairings

| Bad practice | Best practice | Failure it causes | Source |
|---|---|---|---|
| All routes in one `main.py` file | One `APIRouter` per domain with a `prefix`, joined by `app.include_router()` | Unrelated routes share limits and auth by accident | <https://fastapi.tiangolo.com/advanced/request-body-limits/> |
| Assuming a mounted app brings its own body limit | Set the limit on the parent or where the app is mounted, since mounted apps inherit the parent limit | Oversized bodies pass through the mount unchecked | <https://fastapi.tiangolo.com/advanced/request-body-limits/> |
| Custom header assumed visible to browser JavaScript | List browser-read headers in `expose_headers` of `CORSMiddleware` | Frontend reads `null` for the timing header | <https://fastapi.tiangolo.com/tutorial/cors/> |
| Background work scheduled only in operations | Declare `BackgroundTasks` in dependencies too, tasks from each level merge | Scheduling code repeats in every operation | <https://fastapi.tiangolo.com/tutorial/background-tasks/> |
| Middleware assuming inner-first order | Last added middleware runs first on the request path and last on the response path | Timing headers and auth checks run in the wrong layer | <https://fastapi.tiangolo.com/tutorial/middleware/> |
| Slow file work inline with a 200 response | `BackgroundTasks` plus 202 Accepted for work the client need not await | Clients time out waiting for processing to finish | <https://fastapi.tiangolo.com/tutorial/background-tasks/> |

```python
from fastapi import APIRouter, FastAPI

app = FastAPI()
uploads = APIRouter(prefix="/uploads", max_body_size=100 * 1024 * 1024)
app.include_router(uploads)
```

## Sources

- `APIRouter` limits, per-route limits, and mount inheritance: <https://fastapi.tiangolo.com/advanced/request-body-limits/>
- `expose_headers` for browser-visible headers: <https://fastapi.tiangolo.com/tutorial/cors/>
- `BackgroundTasks` dependency merging and 202 Accepted: <https://fastapi.tiangolo.com/tutorial/background-tasks/>
- Middleware stack order and `X-Process-Time` example: <https://fastapi.tiangolo.com/tutorial/middleware/>
