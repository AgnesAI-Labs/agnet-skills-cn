# FastAPI versions and sources

Grounded on 2026-12-22.

## Core versions

| Package | Version | Released | Note |
| --- | --- | --- | --- |
| FastAPI | 0.168.4 | 2026-12-21 | 0.x minors can break while patch releases stay fix-only |
| Starlette | 1.11.2 | 2026-12-19 | Each FastAPI release selects its Starlette; 0.168.4 declares `starlette>=1.6.0` |
| `fastapi[standard]` | 0.168.4 | 2026-12-21 | Pulls `uvicorn`, `httpx`, `httpx2`, `jinja2`, `python-multipart`, `email-validator`, and OpenTelemetry |
| `fastapi-cli` | 0.0.35 | 2026-12-21 | Serves `fastapi dev` |
| Pydantic | 2.14.4 | 2026-11-19 | 0.168.4 declares `pydantic>=2.9.0` |
| `uvicorn` | 0.58.0 | 2026-12-16 | ASGI server for deployment |
| `anyio` | 4.16.0 | 2026-11-01 | Carries the `pytest.mark.anyio` plugin; 0.162.4 required AnyIO 4.1.0 or newer |

## Pick versions

| Package | Version | Released | Note |
| --- | --- | --- | --- |
| `httpx2` | 2.18.1 | 2026-12-07 | Used in current docs |
| `SQLModel` | 0.0.51 | 2026-12-16 | Built on SQLAlchemy 2.1 |
| SQLAlchemy | 2.1.10 | 2026-12-04 | Engine under SQLModel 0.0.51 |
| `asyncpg` | 0.32.0 | 2026-10-06 | Asyncio Postgres driver for async paths |
| PyJWT | 2.15.1 | 2026-09-28 | `jwt.encode` and allowlist `jwt.decode` |
| `pwdlib` | 0.4.2 | 2026-11-15 | `PasswordHash.recommended()` |
| `pydantic-settings` | 2.16.4 | 2026-12-03 | `BaseSettings` with `.env` support |
| `structlog` | 26.1.0 | | Structured application logs |
| `opentelemetry-sdk` | 1.46.2 | 2026-12-17 | Shipped by `fastapi[standard]` |

The Python tool versions (`uv`, `ruff`, `ty`, `pytest`, `hypothesis`) live in `practice-python/references/versions-and-sources.md`.

## Maintenance checks

- Pin policy: FastAPI 0.x minors can carry breaking changes, so new projects pin `fastapi` exactly and leave `starlette` without an exact pin, because a pinned Starlette fights the resolver; add only the security floor `starlette>=1.11.2`. `uv.lock` records the rest.
- The `endoflife.date` products API has no FastAPI record, so FastAPI has no LTS line and no published end-of-support date.
- On 2026-12-12 these repositories were not archived and had pushed in December 2026: `fastapi/fastapi`, `pydantic/pydantic`, `pydantic/httpx2`, `fastapi/sqlmodel`, `astral-sh/ty`, `astral-sh/uv`, `astral-sh/ruff`.
- Sampled OSV records for `fastapi`, `pydantic`, `pyjwt`, `httpx`, `httpx2`, `starlette`, `sqlalchemy`, and `uvicorn` showed no record that affects the listed versions on 2026-12-22. That sample is not complete. On that date an OSV query for the PyPI package returned nothing for the Starlette advisory GHSA-g2cf-gvmv-xqv6 (high, fixed in 1.11.0) or for the three `httpx2` advisories fixed in 2.18.0, which OSV lists only as CVE records with Git ranges. Read each repository's security advisories page as well, and resample on every refresh.
- Layout the docs use: one `FastAPI` app, one router per domain with a `prefix`, one session dependency, tests beside the code (`app/main.py`, `app/test_main.py`), settings in `config.py`. Run locally with `uv run fastapi dev`.

## Sources

https://fastapi.tiangolo.com/release-notes/
https://fastapi.tiangolo.com/deployment/versions/
https://fastapi.tiangolo.com/async/
https://fastapi.tiangolo.com/tutorial/dependencies/
https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-in-path-operation-decorators/
https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/
https://fastapi.tiangolo.com/advanced/advanced-dependencies/
https://fastapi.tiangolo.com/advanced/lifespan/
https://fastapi.tiangolo.com/advanced/request-body-limits/
https://fastapi.tiangolo.com/advanced/opentelemetry/
https://fastapi.tiangolo.com/advanced/testing-lifespan/
https://fastapi.tiangolo.com/advanced/async-tests/
https://fastapi.tiangolo.com/advanced/settings/
https://fastapi.tiangolo.com/tutorial/background-tasks/
https://fastapi.tiangolo.com/tutorial/sql-databases/
https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
https://fastapi.tiangolo.com/tutorial/testing/
https://sqlmodel.tiangolo.com/release-notes/
https://docs.astral.sh/ty/
https://docs.astral.sh/ty/python-version/
https://astral.sh/blog/ty
https://astral.sh/blog/ty-1.0
https://endoflife.date/api/v1/products/python/
https://pypi.org/pypi/fastapi/json
https://pypi.org/pypi/fastapi-cli/json
https://pypi.org/pypi/starlette/json
https://pypi.org/pypi/pydantic/json
https://pypi.org/pypi/httpx/json
https://pypi.org/pypi/httpx2/json
https://pypi.org/pypi/sqlmodel/json
https://pypi.org/pypi/sqlalchemy/json
https://pypi.org/pypi/asyncpg/json
https://pypi.org/pypi/pyjwt/json
https://pypi.org/pypi/pwdlib/json
https://pypi.org/pypi/pydantic-settings/json
https://pypi.org/pypi/uvicorn/json
https://pypi.org/pypi/anyio/json
https://pypi.org/pypi/structlog/json
https://pypi.org/pypi/opentelemetry-sdk/json
