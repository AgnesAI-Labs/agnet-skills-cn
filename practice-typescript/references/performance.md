# TypeScript performance

Grounded on 2026-12-12.

Measure on this stack, then the few changes that reliably matter. Gate commands live in SKILL.md; this file is the measurement side.

| Change to check | Command | What it reports |
|---|---|---|
| `tsc` wall time before and after a `checkers` or `builders` change | `time tsc --noEmit`, then `time tsc --noEmit --checkers N` (default `4`; also `--builders N` under `--build`, or `--singleThreaded`) | Elapsed seconds per run; raise `--checkers` on wide machines (at higher memory cost) and lower it on small CI runners <https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/> |
| Type-aware lint cost per rule | `oxlint --type-aware --debug timings` | A per-rule time table (`native` vs `type-aware`); compare rules within the same run because timing collection adds overhead <https://oxc.rs/docs/guide/usage/linter/type-aware> |
| Node.js hot path | `node --cpu-prof app.js`, then open the emitted `.cpuprofile` | The V8 CPU profile of the run <https://nodejs.org/api/cli.html> |
| Profile output directory and sampling interval | `node --cpu-prof --cpu-prof-dir <dir> --cpu-prof-interval <us> app.js` | Writes the profile into `<dir>` with sampling interval in microseconds (default `1000`) <https://nodejs.org/api/cli.html> |

## Sources

- https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/ (`--checkers` default 4, `--builders`, and `--singleThreaded`)
- https://oxc.rs/docs/guide/usage/linter/type-aware (`--debug timings` per-rule table and measurement overhead note)
- https://nodejs.org/api/cli.html (`--cpu-prof`, `--cpu-prof-dir`, and `--cpu-prof-interval` default 1000 microseconds)
