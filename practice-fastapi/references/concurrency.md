# FastAPI concurrency

Grounded on 2026-12-12.

Each worker process runs one asyncio event loop. `await` yields the loop to other requests. Separate worker processes share no memory. <https://fastapi.tiangolo.com/async/> and <https://fastapi.tiangolo.com/deployment/server-workers/>

Sync versus `async def` choice, yield cleanup, and task sizing stay in `SKILL.md` and are not repeated here.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Cleanup in the wrong layer | Assuming a yield dependency exits before middleware, or a background task finishes before the response | Yield exits run after middleware, and background tasks run after all middleware, so place timing and release logic accordingly | Log the order in a test and assert header then cleanup sequence <https://fastapi.tiangolo.com/tutorial/middleware/> |
| State shared across workers | In-process dicts or counters read under `fastapi run --workers 4` | External store for shared state, workers kept stateless | Two workers return divergent state for the same key <https://fastapi.tiangolo.com/deployment/server-workers/> |
| Post-response errors nobody sees | Raising in a background task and assuming the client observes it | Log inside the task and monitor the logs, the response already went out | A failing task test asserts the log entry while the response already went out <https://fastapi.tiangolo.com/tutorial/background-tasks/> |

## Sources

- Event loop, `await`, and threadpool behavior: <https://fastapi.tiangolo.com/async/>
- Middleware stack order and yield exit timing: <https://fastapi.tiangolo.com/tutorial/middleware/>
- Multiple workers and one process per container: <https://fastapi.tiangolo.com/deployment/server-workers/>
- Background task timing and queue caveat: <https://fastapi.tiangolo.com/tutorial/background-tasks/>
