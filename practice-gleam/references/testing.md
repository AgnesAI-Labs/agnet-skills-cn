# Gleam testing
Grounded on 2026-12-12.

The `gleeunit` runner and `qcheck` property tests. `SKILL.md` already covers the test module layout, the `main` entry, `_test` naming, and `assert`; this file adds only what those leave out.

| # | Smell or trap | Better form | Why it matters |
|---|---|---|---|
| 1 | Assertions through `gleeunit/should`, e.g. `should.be_ok` | The `assert` keyword, e.g. `assert greeting == "hello=world"`; the `should` module is superseded <https://gleeunit.hexdocs.pm/gleeunit/should.html> | The gleeunit `should` page says to use the `assert` keyword instead <https://gleeunit.hexdocs.pm/gleeunit/should.html> |
| 2 | Hand-rolled random loops for invariant checks | `qcheck.given(generator, property)`, which runs the property over generated values and panics on failure; `qcheck.run(config, generator, property)` when a custom `Config` is needed <https://qcheck.hexdocs.pm/qcheck.html> | One property covers the input space instead of a few fixed cases <https://qcheck.hexdocs.pm/qcheck.html> |
| 3 | A failing property with a huge counterexample | Let the integrated shrinking narrow it; failing values are shrunk to an informative minimal case <https://qcheck.hexdocs.pm/qcheck.html> | The minimal case names the bug instead of burying it in noise <https://qcheck.hexdocs.pm/qcheck.html> |
| 4 | `bit_array` generators in a suite that also runs on JavaScript | `byte_aligned_bit_array` or `utf8_bit_array`; plain `bit_array` values crash at runtime on the JavaScript target <https://qcheck.hexdocs.pm/qcheck.html> | The suite passes on Erlang and crashes on JavaScript <https://qcheck.hexdocs.pm/qcheck.html> |
| 5 | Decoders tested on Erlang only | Run decoder suites on both targets; Erlang and JavaScript data shapes can make the same decoder behave differently <https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/dynamic/decode.html> | A decoder that passes on one target fails on the other <https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/dynamic/decode.html> |
| 6 | A flaky property nobody can replay, or a suite that takes too long | `with_seed` to pin the seed for a replay, `with_test_count` to bound the case count <https://qcheck.hexdocs.pm/qcheck.html> | The failure reproduces on demand and the suite stays within budget <https://qcheck.hexdocs.pm/qcheck.html> |
| 7 | Nested `given` or `run` calls to combine generators | One `given` over a single generator built with `bind`, `map`, `map2`, or `tuple2` | The qcheck docs say not to nest `given` or `run`; one combined generator shares one input space <https://qcheck.hexdocs.pm/qcheck.html> |

```gleam
import gleam/int
import gleeunit
import qcheck

pub fn main() {
  gleeunit.main()
}

fn parse_port(text: String) -> Result(Int, Nil) {
  case int.parse(text) {
    Ok(port) if port <= 65535 -> Ok(port)
    _ -> Error(Nil)
  }
}

pub fn port_round_trip_test() {
  use port <- qcheck.given(qcheck.bounded_int(from: 0, to: 65535))
  assert parse_port(int.to_string(port)) == Ok(port)
}
```

## Sources

- https://gleeunit.hexdocs.pm/gleeunit/should.html
- https://qcheck.hexdocs.pm/qcheck.html
- https://gleam-stdlib.hexdocs.pm/1.3.1/gleam/dynamic/decode.html
