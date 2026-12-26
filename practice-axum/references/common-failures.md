# Axum common failures
Grounded on 2026-12-12.

Each row gives the exact rejection text or status, the cause, the fix, and how to confirm it. Body-limit failures live in `security.md`, not here.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `415` with ``Expected request with `Content-Type: application/json` `` | `Json` extractor got a request without that content type | Send `Content-Type: application/json`, or use `String` or `Bytes` for non-JSON bodies | `curl -i` shows `415`; resend with `-H 'Content-Type: application/json'` and see `200` |
| `400` with `Failed to parse the request body as JSON` followed by `: ` and the serde message | The body is not syntactically valid JSON | Fix the payload bytes; check for trailing characters, which axum rejects | The same request with valid JSON syntax returns a different status |
| `422` with `Failed to deserialize the JSON body into the target type` followed by `: ` and the serde message | Valid JSON whose shape does not fit the target type | Align field names and types, or use `Option` fields for values the client may omit | A payload matching the struct returns `200` |
| `400` with `Failed to deserialize query string` followed by `: ` and the serde message | `Query` got a value that does not fit the target type | Align the query struct with what callers send; keep numbers numeric | The corrected query string returns `200` |
| `415` with ``Form requests must have `Content-Type: application/x-www-form-urlencoded` `` | `Form` got the wrong content type | Send the form content type, or switch the extractor to `Json` | Resend with the form content type and see `200` |
| `500` with `No paths parameters found for matched route` | The handler extracted the whole `Request` before `Path`, so the params were consumed | Extract `Path` before `Request`, or take the parts the handler needs instead of the whole request | Reordering the extractors turns the `500` into the expected status |
| `500` with ``Missing request extension: Extension of type `<T>` was not found. Perhaps you forgot to add it? See `axum::Extension`.`` | The `Extension` layer is missing, or its type differs from the extracted type | Add `.layer(Extension(value))` with the exact type, or move the value into `State` | The same request returns the handler status after the layer is added |
| `500` with `No matched path found` | `MatchedPath` was extracted where the router never recorded a match; disabling default features removes `MatchedPath` at compile time | Extract `MatchedPath` only inside routed handlers, or read `Option<MatchedPath>` or `req.extensions().get::<MatchedPath>()` in layers and fallbacks | The handler status replaces the `500` once `MatchedPath` is read on a matched route or handled as optional |

The exact bodies and statuses above come from the rejection source.

## Sources

- `Json`, `Query`, `Form`, `Extension`, `Path`, and `MatchedPath` rejection bodies and statuses: <https://docs.rs/axum/latest/src/axum/extract/rejection.rs.html>
- `Path` must be extracted before the request body is consumed: <https://docs.rs/axum/latest/src/axum/extract/rejection.rs.html>
- `Extension` rejection body and status: <https://docs.rs/axum/latest/src/axum/extension.rs.html>
- Unit and `(Error)` rejection bodies: the inner error text follows `: `: <https://docs.rs/axum-core/latest/src/axum_core/macros.rs.html>
- `MatchedPath` feature gate and extension access: <https://docs.rs/axum/latest/src/axum/extract/matched_path.rs.html>
