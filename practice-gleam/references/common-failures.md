# Gleam common failures
Grounded on 2026-12-12.

Symptom, cause, fix, and how to confirm. Each row is specific to this stack. Facts already in `SKILL.md` are not repeated here.

| # | Symptom | Cause | Fix | Confirm |
|---|---|---|---|---|
| 1 | `x / 0` or `x % 0` silently evaluates to `0` | The `/` and `%` operators define division by zero as `0` because Gleam has no partial operators; `int.divide` and `int.remainder` return an `Error` instead <https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/int.html> | Check the divisor before dividing, or restructure so zero cannot reach the operator | `glinter` flags `x / 0` and `x % 0` with `division_by_zero` at error level <https://raw.githubusercontent.com/pairshaped/glinter/master/llms.txt> |
| 2 | `int.base_parse("48", 1)` returns `Error(Nil)` on valid-looking input | Only bases 2 to 36 are supported; anything outside returns `Error(Nil)` <https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/int.html> | Validate the base first or surface the `Error(Nil)` to the caller | `assert int.base_parse("48", 37) == Error(Nil)` <https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/int.html> |
| 3 | A `*_test` function in `src/` never runs | `gleeunit.main()` only discovers test functions in the `test` directory <https://gleeunit.hexdocs.pm/gleeunit.html> | Move the test into the `test` directory | The function appears in the `gleam test` output |
| 4 | `glinter` reports `unused_exports` on a function that is used | The function is only called from FFI; the linter cannot see the call <https://raw.githubusercontent.com/pairshaped/glinter/master/llms.txt> | Keep the function and suppress that rule for the file under `[tools.glinter.ignore]` in `gleam.toml` <https://raw.githubusercontent.com/pairshaped/glinter/master/llms.txt> | `gleam run -m glinter` is clean on the file |
| 5 | `json.parse` on a cut-off payload returns `Error(UnexpectedEndOfInput)` | The input ended mid-value; the decoder reports where it stopped <https://gleam-json.hexdocs.pm/gleam/json.html> | Match on the `Error` branch and reject or re-request the payload instead of asserting `Ok` <https://gleam-json.hexdocs.pm/gleam/json.html> | A truncated fixture yields the `UnexpectedEndOfInput` branch, not a crash |
| 6 | `json.parse` on a well-formed payload returns `Error(UnableToDecode(errors))` | The JSON shape does not match the decoder: a field name or type differs <https://gleam-json.hexdocs.pm/gleam/json.html> | Align the decoder fields with the payload, or log `errors` to see which field failed <https://gleam-json.hexdocs.pm/gleam/json.html> | The fixture decodes to `Ok` after the decoder fix |

## Sources

- https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/int.html
- https://raw.githubusercontent.com/pairshaped/glinter/master/llms.txt
- https://gleam.run/writing-gleam/
- https://gleam-json.hexdocs.pm/gleam/json.html
