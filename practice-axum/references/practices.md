# Axum handler and API practices
Grounded on 2026-12-12.

Each row pairs a bad practice with the best practice and names the failure the bad one causes. These rows cover handler and API design only; version picks and migration facts stay in `SKILL.md`.

| Bad practice | Best practice | Failure it causes | Source |
|---|---|---|---|
| Parsing the same header, token, or claim inside every handler | Write one extractor that implements `FromRequestParts` and return its rejection on bad input | Auth and parsing logic drifts between handlers, and one route forgets a check | <https://docs.rs/axum/latest/axum/extract/struct.State.html> |
| Passing the whole `AppState` into handlers that need one field | Implement `FromRef<AppState>` for the substate and extract `State<Sub>` | Handlers depend on state they never use, so splitting the router later breaks every signature | <https://docs.rs/axum/latest/axum/extract/struct.State.html> |
| Capturing config in a closure per route | Provide shared values once with `State` and extract them in handlers | Config is copied into each closure; the axum docs call this the most verbose approach | <https://docs.rs/axum/latest/axum/index.html> |
| Matching on every extractor failure inside the handler body | Take `Result<T, T::Rejection>` as the extractor and match once | Happy-path code nests inside error handling, and one rejection variant goes unhandled after an axum upgrade | <https://docs.rs/axum/latest/axum/extract/index.html> |
| Nesting routers and letting the state type stay inferred everywhere | Annotate inner routers as `Router<AppState>` when they are built apart from `with_state` | `nest` or `merge` fails with a type error far from the route that caused it | <https://docs.rs/axum/latest/axum/extract/struct.State.html> |
| Hand-editing an OpenAPI file next to the handlers | Derive schemas on the DTOs and register handlers with `utoipa_axum::routes!`, then serve the spec from `OpenApiRouter::split_for_parts` | The documented shape and the accepted shape diverge, and clients code against fields the server rejects | <https://docs.rs/utoipa-axum/latest/utoipa_axum/> |

A handler takes `FromRequestParts` extractors first and at most one body extractor last; the body extractor must be the final argument or the code does not compile.

```rust
use axum::{extract::{Path, State}, Json};

#[derive(Clone)]
struct AppState { /* pool, config */ }

async fn get_user(
    State(state): State<AppState>,
    Path(id): Path<u64>,
    Json(patch): Json<sonic_rs::Value>,
) {
    // ...
}
```

## Sources

- Sharing state with handlers, `State` cloning per request, and `Arc` guidance: <https://docs.rs/axum/latest/axum/index.html>
- `State` extractor, `FromRef` substates, router composition, and the library-author extractor pattern: <https://docs.rs/axum/latest/axum/extract/struct.State.html>
- Extractor order, one body extractor last, and `Result` extractor handling: <https://docs.rs/axum/latest/axum/extract/index.html>
- `OpenApiRouter`, `routes!`, and `split_for_parts`: <https://docs.rs/utoipa-axum/latest/utoipa_axum/>
