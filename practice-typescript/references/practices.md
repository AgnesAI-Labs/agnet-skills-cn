# TypeScript practices

Grounded on 2026-12-12.

Paired rows for reviewing existing TypeScript or JavaScript. Load this file only when the task reviews existing code or designs a public API. SKILL.md covers the picks and the changed syntax; this file covers judgment calls in review.

| Bad practice | Best practice | Failure the bad one causes |
|---|---|---|
| Publishing a package with only `"main"` in `package.json` | Define `"exports"` in `package.json` to declare public entry points <https://nodejs.org/api/packages.html#package-entry-points> | Consumers deep-import internal paths that break on refactors |
| Omitting `"type"` in `package.json` | Set `"type": "module"` (or `"commonjs"`) explicitly <https://nodejs.org/api/packages.html#determining-module-system> | Node.js falls back to ambiguous-file syntax detection on `.js` files, adding load overhead and breaking if defaults shift |
| Exported APIs relying on inferred union or property order across files | Add explicit return types and type arguments at public boundaries <https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/> | Parallel checking in TS 7 sorts unions and properties deterministically by content, breaking inference that depended on declaration order |
| Relying on pnpm's built-in non-strict `minimumReleaseAge` default | Set `minimumReleaseAge` explicitly in `pnpm-workspace.yaml` (minutes), which turns `minimumReleaseAgeStrict` to `true` across direct and transitive dependencies <https://pnpm.io/settings/dependency-resolution> | Without explicit configuration, pnpm falls back to immature versions published minutes ago when no older release matches |

## Sources

- https://nodejs.org/api/packages.html#package-entry-points (`"exports"` encapsulates internal paths and prevents unexported imports)
- https://nodejs.org/api/packages.html#determining-module-system (explicit `"type"` avoids ambiguous-file syntax detection overhead)
- https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/ (explicit type arguments and annotations avoid inference drift under deterministic type ordering)
- https://pnpm.io/settings/dependency-resolution (`minimumReleaseAge` defaults to 1440 minutes non-strict; setting it explicitly turns `minimumReleaseAgeStrict` to `true` across direct and transitive dependencies)
