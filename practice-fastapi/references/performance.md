# FastAPI performance

Grounded on 2026-12-12.

Read this when the task optimizes a measured hot path. Body caps, task sizing, and the sync versus async rule live in `SKILL.md` and `concurrency.md`.

## How to profile

Add a timing middleware with `time.perf_counter` and read `X-Process-Time` per endpoint before changing code. <https://fastapi.tiangolo.com/tutorial/middleware/>

```python
import time

from fastapi import FastAPI, Request

app = FastAPI()

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time"] = str(time.perf_counter() - start_time)
    return response
```

## Changes that reliably matter

| Change | How to apply | How to measure |
|---|---|---|
| Scale past one core | `fastapi run --workers 4`, one process per container on Kubernetes | Compare latency and throughput before and after adding workers <https://fastapi.tiangolo.com/deployment/server-workers/> |
| Reuse downstream connections | Share one `AsyncClient` with `Depends(github_client, scope="lifespan")` instead of building a client per request | Watch downstream latency drop as connections reuse across requests <https://fastapi.tiangolo.com/advanced/lifespan/> |

## Sources

- `X-Process-Time` middleware with `time.perf_counter`: <https://fastapi.tiangolo.com/tutorial/middleware/>
- Worker count, single process default, and container note: <https://fastapi.tiangolo.com/deployment/server-workers/>
- Shared lifespan HTTP client and connection reuse: <https://fastapi.tiangolo.com/advanced/lifespan/>
