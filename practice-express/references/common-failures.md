# Express common failures

Grounded on 2026-12-12.

Read this when a build, test, or run fails and the cause is not yet known. Each row names the symptom, the cause, the fix, and how to confirm.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `TypeError` at startup from `express.json({ limit: "huge!" })` | The value is not a number of bytes or a string the `bytes` library can parse, so creation throws | Pass a byte count or a parseable string such as `"100kb"` | App boots, then an oversized body is rejected before the handler runs <https://expressjs.com/en/5x/api/express/> |
| `MulterError` with `code` `"LIMIT_FILE_SIZE"`, plus `field` and `filename` | A file exceeds `limits.fileSize` | Raise `fileSize` for that route or shrink the client payload | A small file passes and a large one asserts the same `code` <https://expressjs.com/en/resources/middleware/multer/> |
| `MulterError` with `code` `"LIMIT_UNEXPECTED_FILE"` on a text-only form | The route uses `.none()` but a file was sent, or `upload.single("avatar")` names a field the form does not send | Match the field name to the form and keep `enctype="multipart/form-data"` | A retry populates `req.file` with the expected file <https://expressjs.com/en/resources/middleware/multer/> |
| Server-sent events stall while `compression()` is on | The compressor buffers a window of output before flushing | Call `res.flush()` after each `res.write` and clear the timer on `res.on("close")` | The client receives a ping on the expected interval <https://expressjs.com/en/resources/middleware/compression/> |
| A missing static file runs later routes instead of returning 404 | `fallthrough` defaults to `true`, so misses call `next()` | Set `{ fallthrough: false }` for a strict single directory | A missing file reaches error middleware instead of app routes <https://expressjs.com/en/5x/api/express/> |
| `TypeError` when calling a router function directly as `router(req, res)` | Express 5 throws when `next` is missing | Mount with `app.use()` or pass `next` through | The request flows through the router middleware chain <https://expressjs.com/en/5x/api/router/> |

## Sources

- `express.json` `limit` parsing and `TypeError`: <https://expressjs.com/en/5x/api/express/>
- `MulterError` codes, `field`, `filename`, and `.none()`: <https://expressjs.com/en/resources/middleware/multer/>
- `res.flush` and the server-sent events example: <https://expressjs.com/en/resources/middleware/compression/>
- `express.static` `fallthrough` values: <https://expressjs.com/en/5x/api/express/>
- Router called directly and the `next` requirement: <https://expressjs.com/en/5x/api/router/>
