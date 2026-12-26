# Gleam practices
Grounded on 2026-12-12.

Paired rows for reviewing existing Gleam code or designing a public API. Each row is specific to this stack. Facts already in `SKILL.md` are not repeated here.

| # | Bad practice | Best practice | Failure the bad one causes |
|---|---|---|---|
| 1 | An error type with one variant per dependency, e.g. `FileError`, `TomlError` | Design variants around the business domain and carry the lower-level reason as a field, e.g. `NoteCouldNotBeRead(path: String, reason: simplifile.FileError)` <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> | Callers match on plumbing instead of meaning; a swapped dependency renames every error <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> |
| 2 | `panic as "cannot get first of empty list"` for bad input in library code | Return `Result(T, E)`; panic only at the application boundary <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> | One bad input crashes the whole process instead of returning an error <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> |
| 3 | A record with every field `Option`, e.g. `Visitor(id: Option(Int), email: Option(String))` | Model the states as variants, e.g. `LoggedInUser(id: Int, email: String)` and `Guest` <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> | Half-filled values (`id` set, `email` unset) compile and reach downstream code <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> |
| 4 | A `Bool` flag per unrelated meaning, e.g. `is_student: Bool` | A custom type with named variants, e.g. `role: Role` with `Student` and `Teacher` <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> | One bool is mistaken for another; a third state forces a refactor <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> |
| 5 | A result-returning twin named after a pattern, e.g. `monadic_bind` | Keep the domain name; use the `try_` prefix only when there is no better domain name, e.g. `try_map` beside `map` <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> | Abstract names hide what the function does from every call site <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> |
| 6 | Conversion names with filler verbs, e.g. `json_into_string`, or repeating the module name, e.g. `identifier_to_string` inside `my_app/identifier` | Name conversions `x_to_y` and drop the module name when it matches the type, e.g. `to_string`; use the encoding name when one exists, e.g. `date_to_rfc3339` <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> | Qualified call sites read as stutter (`identifier.identifier_to_string`) and formats stay vague <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> |
| 7 | Test helpers as private functions imported across modules, or public helpers in the main API | Put shared test helpers in an internal module, e.g. `src/vars/internal.gleam`, and make them public there <https://gleam.run/writing-gleam/> | Either the helper leaks into the public API or test modules cannot import it <https://gleam.run/writing-gleam/> |
| 8 | An HTTP client library that sends requests itself | The sans-io split: `create_user_request` builds a `Request(String)` and `create_user_response` parses a `Response(String)`; the caller supplies the transport <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> | The library works on one target only and callers cannot add retries or rate limits <https://gleam.run/documentation/conventions-patterns-and-anti-patterns/> |
| 9 | Dependencies pinned with `=` or left floating | Version bounds in `gleam.toml`, e.g. `envoy = ">= 1.2.0 and < 2.0.0"`, with `manifest.toml` checked into version control <https://gleam.run/writing-gleam/> | Builds resolve differently across machines; `manifest.toml` is not uploaded to Hex so ranges are the contract <https://gleam.run/writing-gleam/> |

```gleam
import gleam/http.{Post}
import gleam/http/request

pub fn create_user_request(name: String) -> request.Request(String) {
  request.new()
  |> request.set_method(Post)
  |> request.set_host("example.com")
  |> request.set_body(name)
}
```

## Sources

- https://gleam.run/documentation/conventions-patterns-and-anti-patterns/
- https://gleam.run/writing-gleam/
