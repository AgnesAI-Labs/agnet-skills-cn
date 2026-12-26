# Gleam security
Grounded on 2026-12-12.

Hazards specific to this stack. Each row names the unsafe form, the safe form, and the tool or flag that detects it. The `panic` ban lives in `practices.md` and is not repeated here.

| # | Hazard | Unsafe | Safe | Detection |
|---|---|---|---|---|
| 1 | Untrusted JSON crashed on with `let assert Ok` | Asserting `Ok` on `json.parse` output, so a malformed body panics the process | `json.parse(from: input, using: decoder)` returns `Result(t, DecodeError)`; match the `Error` branch and reject the input <https://gleam-json.hexdocs.pm/gleam/json.html> | The `DecodeError` variants (`UnexpectedEndOfInput`, `UnexpectedByte`, `UnexpectedSequence`, `UnableToDecode`) name the failure <https://gleam-json.hexdocs.pm/gleam/json.html> |
| 2 | Untyped decode of dynamic data | Passing `Dynamic` values straight into business logic | Build a typed `Decoder` with `field`, `subfield`, and `one_of`, and reject input the decoder cannot shape <https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/dynamic/decode.html> | Code review |
| 3 | Shell injection through subprocess calls | Interpolating user input into `child_process.shell(cmd)` | `child_process.from_name(bin)` with `child_process.args([...])` and `child_process.run(stdio.capture(True))`, so arguments never pass through a shell <https://child-process.hexdocs.pm/child_process.html> | Code review: each `child_process.shell` call takes a constant string <https://child-process.hexdocs.pm/child_process.html> |
| 4 | Secrets in source or logs | A hardcoded key, or printing one with `echo` or `string.inspect` | Read secrets at startup with `envoy.get(name)` and never log them <https://envoy.hexdocs.pm/envoy.html> | Code review; no secret value reaches a log or error message |
| 5 | Floating dependency pins | A git dependency tracking `main` or another branch name | Pin git dependencies to a commit sha `ref` so a moved branch cannot silently change the build <https://gleam.run/documentation/gleam-toml-reference/> | Code review; no git dependency tracks a branch name |

```gleam
import envoy

pub fn api_key() -> Result(String, Nil) {
  envoy.get("API_KEY")
}
```

## Sources

- https://gleam-json.hexdocs.pm/gleam/json.html
- https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/dynamic/decode.html
- https://child-process.hexdocs.pm/
- https://envoy.hexdocs.pm/envoy.html
- https://raw.githubusercontent.com/pairshaped/glinter/master/llms.txt
- https://child-process.hexdocs.pm/child_process.html
- https://gleam.run/documentation/gleam-toml-reference/
