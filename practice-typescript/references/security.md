# TypeScript security

Grounded on 2026-12-12.

| Hazard | Unsafe form | Safe form | Detector |
|---|---|---|---|
| Secrets logged | `console.log` of a token, `Authorization` header, or cookie | Redact secrets at the logger, never in the log call | Enable `oxlint` `eslint/no-console` (in the `Restriction` category) to flag stray console calls <https://oxc.rs/docs/guide/usage/linter/rules/eslint/no-console.html> |
| Command string built from input | `` exec(`tool ${userInput}`) `` | `execFile('tool', [userInput])`; `execFile` spawns no shell by default | Code review for string-interpolated commands <https://nodejs.org/api/child_process.html> |
| Filesystem path from input | `readFile(userPath)` with no check | Resolve the path and confirm it stays inside the intended directory | Code review on every `node:fs` call with a derived path |
| `eval` or `new Function` on untrusted input | `eval(userExpr)` or `new Function(userExpr)` | A safe expression parser; never the JS compiler | `oxlint` `eslint/no-eval` (on by default) for direct `eval` and `typescript/no-implied-eval` (type-aware) for `new Function` and string timer arguments <https://oxc.rs/docs/guide/usage/linter/rules/eslint/no-eval.html> <https://oxc.rs/docs/guide/usage/linter/rules/typescript/no-implied-eval.html> |
| Env read without a check | `process.env.KEY` passed straight into config | Parse `process.env` with a `valibot` schema at startup | A missing or malformed key fails at startup, not at first use |
| Unreviewed install scripts | A dependency with postinstall code installed unseen, or `dangerouslyAllowAllBuilds: true` | Approve explicitly in `allowBuilds` in `pnpm-workspace.yaml` (or run `pnpm approve-builds`); keep `strictDepBuilds` at its `true` default | `pnpm install` fails with `ERR_PNPM_IGNORED_BUILDS` otherwise <https://pnpm.io/settings/build> |
| Prototype pollution from untrusted JSON (`CWE-1321`) | `Object.assign(target, JSON.parse(untrusted))` or recursive deep merge of user input | Validate input against a schema, create maps with `Object.create(null)`, check keys with `Object.hasOwn(obj, key)`, and disable `__proto__` with `--disable-proto=throw` | Tests sending `{"__proto__": {"polluted": true}}` and `{"__proto__": null}` payloads <https://nodejs.org/learn/getting-started/security-best-practices> |
| Timing leak comparing secrets (`CWE-208`) | `providedToken === expectedToken` | Compare equal-length secret buffers with `crypto.timingSafeEqual`; hash passwords with `crypto.scrypt` | Code review of token, HMAC, and credential checks <https://nodejs.org/learn/getting-started/security-best-practices> |
| HTTP server DoS or request smuggling (`CWE-400`, `CWE-444`) | `net.createServer` without socket `error` handler, unset HTTP timeouts, or `insecureHTTPParser: true` | Attach socket `error` handlers, configure `headersTimeout`, `requestTimeout`, and `keepAliveTimeout`, and never enable `insecureHTTPParser` | Code review of `http.createServer` and `net.createServer` setup <https://nodejs.org/learn/getting-started/security-best-practices> |
| Unrestricted runtime capabilities | Running services or untrusted tooling with ambient full fs, child-process, and network access | Constrain the process with Node.js `--permission` and explicit `--allow-fs-read`, `--allow-fs-write`, and `--allow-child-process` flags | Startup command review and `process.permission.has(...)` checks <https://nodejs.org/learn/getting-started/security-best-practices> |

## Sources

- https://nodejs.org/api/child_process.html (`execFile` does not spawn a shell by default; `exec` always does)
- https://oxc.rs/docs/guide/usage/linter/rules/eslint/no-console.html (`eslint/no-console`, category `Restriction`)
- https://oxc.rs/docs/guide/usage/linter/rules/eslint/no-eval.html (`eslint/no-eval`, turned on by default for `eval()`)
- https://oxc.rs/docs/guide/usage/linter/rules/typescript/no-implied-eval.html (`typescript/no-implied-eval`, turned on with type-aware linting for `new Function` and string timers)
- https://pnpm.io/settings/build (`allowBuilds`, `strictDepBuilds` default `true`, `ERR_PNPM_IGNORED_BUILDS`, and `dangerouslyAllowAllBuilds` warning)
- https://nodejs.org/learn/getting-started/security-best-practices (CWE-1321 prototype pollution, CWE-208 `timingSafeEqual`, CWE-400/CWE-444 HTTP DoS and `insecureHTTPParser`, and the `--permission` model)
