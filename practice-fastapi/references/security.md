# FastAPI security

Grounded on 2026-12-12.

Read this when the task handles untrusted input, authentication, secrets, file paths, or uploads. Password hashing, JWT allowlists, response model splits, and body caps stay in `SKILL.md`.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Credentialed CORS open to any site | `allow_origins=["*"]` with `allow_credentials=True` | Explicit `allow_origins` list with `allow_credentials=True` | Send an `OPTIONS` preflight and assert the exact origin, not `*` <https://fastapi.tiangolo.com/tutorial/cors/> |
| CSRF through plain text JSON | Pydantic `Json` for request data, parsed from `text/plain` without a preflight | Declare the body model directly so JSON needs a JSON `Content-Type` | Post JSON as `text/plain` and assert the request is rejected <https://fastapi.tiangolo.com/advanced/strict-content-type/> |
| Worker memory exhaustion on upload | `Annotated[bytes, File()]` for large files, whole body in memory | `UploadFile` so content spools to disk past the size limit | Search file params with `rg "bytes, File"` and convert each hit <https://fastapi.tiangolo.com/tutorial/request-files/> |
| Path traversal through upload names | `open(file.filename)` or trusting `content_type` for dispatch | `os.path.basename` plus a random stored name, and an allowlist on `content_type` | Upload `filename` `"../../x"` and assert it stays inside the target dir <https://fastapi.tiangolo.com/tutorial/request-files/> |
| Internal detail in error responses | Returning `str(exc)` or `exc.body` to the client | Return `loc` and `msg` extracts and log the full error server side; echo `exc.body` only while debugging | A 422 response carries no `body` or file paths <https://fastapi.tiangolo.com/tutorial/handling-errors/> |
| Spoofed proxy headers | Trusting `X-Forwarded-For`, `X-Forwarded-Proto`, and `X-Forwarded-Host` from any client | Pass `--forwarded-allow-ips` with only the proxy IPs | Send a request with a forged `X-Forwarded-For` header and assert the app ignores it <https://fastapi.tiangolo.com/advanced/behind-a-proxy/> |

## Sources

- `allow_origins`, `allow_credentials`, and the wildcard rule: <https://fastapi.tiangolo.com/tutorial/cors/>
- `bytes` versus `UploadFile`, spooled files, and `filename` as the client-supplied name: <https://fastapi.tiangolo.com/tutorial/request-files/>
- `UploadFile` size counting toward `max_body_size`: <https://fastapi.tiangolo.com/advanced/request-body-limits/>
- `RequestValidationError` leak warning: <https://fastapi.tiangolo.com/tutorial/handling-errors/>
- Pydantic `Json` CSRF risk and strict content type checking: <https://fastapi.tiangolo.com/advanced/strict-content-type/>
- Proxy forwarded headers and `--forwarded-allow-ips`: <https://fastapi.tiangolo.com/advanced/behind-a-proxy/>
