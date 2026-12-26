# FastAPI common failures

Grounded on 2026-12-12.

Read this when a build, test, or run fails and the cause is not yet known. Each row names the symptom, the cause, the fix, and how to confirm.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| Browser blocks the call while `curl` succeeds | Origin missing from `allow_origins`, or `allow_origins` is `["*"]` with `allow_credentials` set | List explicit origins in `allow_origins` | An `OPTIONS` preflight returns the allow headers for the frontend origin <https://fastapi.tiangolo.com/tutorial/cors/> |
| 422 response with a `detail` array of `loc`, `msg`, and `type` entries | Request body or path value fails model validation | Align the model types and required fields with the failing `loc` | A valid payload returns 200 and the log shows the failing `loc` <https://fastapi.tiangolo.com/tutorial/handling-errors/> |
| Streamed upload is truncated or published half written | The handler publishes the temp file before finishing the read | Finish `await myfile.read()` or the chunk copy before publishing | Downloaded bytes match the uploaded bytes exactly <https://fastapi.tiangolo.com/advanced/request-body-limits/> |
| File or form params fail though the code looks right | `python-multipart` is missing, so form data has no parser | `uv add python-multipart` and keep it in the locked tree | The same upload request succeeds after install <https://fastapi.tiangolo.com/tutorial/request-files/> |
| Custom `HTTPException` handler never fires for some errors | Handler registered on FastAPI's `HTTPException` only, missing Starlette-internal raises | Register on `StarletteHTTPException` from `starlette.exceptions` | Both app-raised and extension-raised errors reach the handler <https://fastapi.tiangolo.com/tutorial/handling-errors/> |

## Sources

- `CORSMiddleware` options, wildcard rule, and preflight handling: <https://fastapi.tiangolo.com/tutorial/cors/>
- Validation error shape, `RequestValidationError`, and `exc.errors()`: <https://fastapi.tiangolo.com/tutorial/handling-errors/>
- Whole-body limit counting and finishing the read before publish: <https://fastapi.tiangolo.com/advanced/request-body-limits/>
- `python-multipart` install note and `UploadFile` attributes: <https://fastapi.tiangolo.com/tutorial/request-files/>
