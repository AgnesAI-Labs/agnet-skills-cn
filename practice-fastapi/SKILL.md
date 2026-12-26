---
name: "practice-fastapi"
name_zh: "《FastAPI》开发实践"
description: "Use when writing, reviewing, or refactoring FastAPI code. Not for plain Starlette services or Django projects."
description_zh: "适用于编写、审查或重构 FastAPI 代码。不适用于纯 Starlette 服务或 Django 项目。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "practice"
  - "fastapi"
  - "development"
examples:
  - "Use practice fastapi for this task"
  - "Help me apply practice fastapi to my current project"
examples_zh:
  - "使用《FastAPI》开发实践处理此任务"
  - "帮助我将《FastAPI》开发实践应用到当前项目中"
---

# FastAPI practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill changes the FastAPI forms an agent writes from memory: dependency declaration, lifespan, sync and async paths, request limits, and auth.

## Before you write

Read `pyproject.toml`, `uv.lock`, `.python-version`, and the `[tool.ruff]` section. The project's FastAPI and Python pins win; never raise a pin unasked and never hand-edit `uv.lock`. Python tooling (`uv`, `ruff`, `ty`, `pytest`) follows the project's Python setup and `practice-python`.

FastAPI `0.162.6` dropped Python 3.10, so its minimum is `requires-python = ">=3.11"`. That is only FastAPI's floor. A new project takes its Python floor from `practice-python`, which is higher; on `>=3.11` the newer syntax forms there do not apply.

Grounded on 2026-12-22 against FastAPI 0.168.4, Starlette 1.11.2, Pydantic 2.14.4, SQLModel 0.0.51. FastAPI only requires `starlette>=1.6.0`, so an existing lock can hold a vulnerable Starlette. In versions before 1.11.0, one multipart request can stall the event loop of an app that reads form data (CVE-2026-155725). If `uv.lock` holds a version below 1.11.2, report it. When the user agrees to the upgrade, run `uv lock --upgrade-package starlette` and confirm 1.11.2 or newer.

## Picks for new code

| Pick | Replaces | Why |
| --- | --- | --- |
| `httpx2` | `httpx`, `requests` | The current docs use it, and `fastapi[standard]` ships it beside `httpx`. |
| `pwdlib` with `argon2`, plus `PyJWT` | `passlib`, hand-rolled JWT | Tutorial pair: `PasswordHash.recommended()` and allowlist decode. |
| `SQLModel` | Raw SQL, hand-rolled sessions | One typed model family serves the table, the request, and the response. |
| `pydantic-settings` | Inline `os.environ` reads | Typed `BaseSettings` with validation, `.env` support, and test overrides. |
| `HTTPException` with `fastapi.status` | Ad hoc `JSONResponse` errors | Stable codes, and `WWW-Authenticate` where auth fails. |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Changed in |
| --- | --- | --- |
| `q: str = Depends(get_q)` | `Annotated[str, Depends(get_q)]`. A bare `= Depends()` default passes a `Depends` object on a direct call. | Current docs |
| `Depends(fn)` repeated in `dependencies=[...]` | Reuse the `Annotated` dependency aliases in `dependencies=[...]` | 0.167.0 |
| Setup in `@app.on_event("startup")` | A `lifespan` context manager, or `Depends(..., scope="lifespan")`. `on_event` is deprecated and skipped when `lifespan` is set. | Lifespan dependencies 0.166.0 |
| A `@contextmanager` or `@asynccontextmanager` function wrapped in a second yield dependency | Pass the decorated function directly to `Depends()` | 0.168.0 |
| Unbounded fan-out of one dependency | `Depends(get_pool, max_concurrency=...)` | 0.163.0 |
| A yield dependency that skips cleanup on cancel | Code after `yield` also runs when cancelled | Fixed 0.162.5 and 0.162.7 |
| `async def` on every path operation | `def` for blocking libraries, `async def` only to `await`. Sync paths run in a threadpool; a blocking call inside `async def` stalls every request on the loop. | Current docs |
| No cap on uploads | `FastAPI(max_body_size=...)`, tightened per router or per path operation; over the limit returns 413 | 0.164.0 |
| Unbounded multipart fields | `form_limits` with `max_fields`, `max_files`, `max_part_size`; defaults 1000, 1000, and 1 MiB | 0.165.0 |
| An omitted `bool` form field read as `False` | Declare an explicit default; an omitted field uses it | 0.162.0 |
| One model for table, input, and output | `HeroCreate`, `Hero`, and `HeroPublic`. Returning the table model leaks password hashes and internal fields. | Current docs |
| `.dict()` on a model | `.model_dump()`, for example `model_dump(exclude_unset=True)` | 0.162.0 |
| `passlib` context for hashing | `pwdlib` `PasswordHash.recommended()`; `passlib` only to read legacy hashes | Current docs |
| JWT decode without an allowlist | `jwt.decode(token, key, algorithms=[ALGORITHM])` with `exp` and `sub` | Current docs |
| A 401 without a header | `headers={"WWW-Authenticate": "Bearer"}` | Current docs |
| An early return for an unknown user | Verify a `DUMMY_HASH` so timing stays constant | Current docs |
| `BackgroundTask` singular as a path parameter | `BackgroundTasks` from `fastapi` | Current docs |
| `TestClient` inside an `async def` test | `AsyncClient` with `ASGITransport(app=app)` and `@pytest.mark.anyio` | Current docs |
| Tests that skip startup | Enter `with TestClient(app)` in sync tests, or wrap `AsyncClient` in `LifespanManager` from `asgi-lifespan` | Current docs |
| Loop-bound objects built at import time | Build them inside async functions or in lifespan, to avoid `Task attached to a different loop` | Current docs |
| A new `Settings()` per request | `pydantic-settings` `BaseSettings` subclass behind an `@lru_cache` dependency; override it in tests | Current docs |

Rules without a table row:

- `BackgroundTasks` holds small tasks only. Heavy work goes to a queue, because a slow task holds the worker past the response.
- Import-time setup skips shutdown and breaks across event loops.
- Middleware that reads the body before routing forces the app-level limit to be the largest upload; prefer limits per path operation.
- `fastapi[standard]` ships OpenTelemetry tracing, metrics, and logs by default; configure a monitoring service to receive them.

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

FastAPI adds no gate of its own. Run the gates in `practice-python`, including its type check, unchanged.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
| --- | --- |
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
