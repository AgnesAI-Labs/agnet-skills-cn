# React versions and sources

Grounded on 2026-12-22.

## Versions

| Item | Version | Released | Supported until | Source |
|---|---|---|---|---|
| React and React DOM | 19.3.1 | 2026-10-14 | not tracked; endoflife.date lists no EOL | npm: react, react-dom |
| React Compiler (`babel-plugin-react-compiler`, `react-compiler-runtime`) | 1.0.0 | 2025-10-07 | n/a | npm |
| `@vitejs/plugin-react` | 6.4.0 | 2026-12-22 | n/a | npm; peer vite 8; Node 20.19 or newer, or 22.12 or newer |
| Vite | 8.4.5 | 2026-12-21 | n/a | npm: vite |
| `@rolldown/plugin-babel` | 0.3.2 | 2026-11-27 | n/a | npm |
| ESLint | 10.17.0 | 2026-12-11 | n/a | npm: eslint |
| `eslint-plugin-react-hooks` | 7.1.1 | 2026-04-17 | n/a | npm; peer `eslint ^10.0.0` |
| oxlint (checked for react-hooks parity) | 1.99.0 | 2026-12-21 | n/a | npm: oxlint; PRs 29832 and 30954 shipped in GitHub release oxlint_v1.98.0 |
| `@testing-library/react` | 16.3.3 | 2026-08-27 | n/a | npm |
| `@testing-library/user-event` | 14.6.15 | 2026-12-10 | n/a | npm |
| `@testing-library/jest-dom` | 8.0.0 | 2026-11-19 | n/a | npm; Vitest entry supports Vitest 5 |
| `@tanstack/react-query` | 5.108.9 | 2026-12-18 | n/a | npm |
| React Router | 8.5.5 | 2026-12-16 | n/a | npm; requires Node >=22.22 and React >=19.2.7; `@react-router/dev` takes Vite ^7 or ^8; ESM only |
| `react-error-boundary` | 6.1.7 | 2026-12-07 | n/a | npm |

Node.js and TypeScript versions belong to practice-typescript.

## Maintenance checks for picks

| Pick | Archive status on 2026-12-12 | Advisory check |
|---|---|---|
| `facebook/react` | Not archived; pushed 2026-12-12 | Not run for React 19.3.1 on 2026-12-12 |
| Vite (`vitejs/vite`) | Not archived; pushed 2026-12-11 | Not run on 2026-12-12 |
| `@tanstack/react-query` | Not archived; pushed 2026-12-12 | Not run on 2026-12-12 |
| React Router (`remix-run/react-router`) | Not archived; pushed 2026-12-09 | Not run on 2026-12-12 |
| `react-error-boundary` | Not archived; pushed 2026-12-07 | Not run on 2026-12-12 |
| `@testing-library/react` | Not archived; last push 2026-08-27 | Not run on 2026-12-12 |
| `@testing-library/jest-dom` | Not archived; pushed 2026-11-19 | Not run on 2026-12-12 |
| oxlint react-hooks rules | Oxc repository active; issue 29823 closed 2026-12-07 | Parity gaps and fixes recorded in practice-react |

## Sources

- https://react.dev/blog/2026/09/09/react-19-3
- https://react.dev/blog/2025/10/01/react-19-2
- https://react.dev/blog/2025/10/07/react-compiler-1
- https://react.dev/blog/2024/12/05/react-19
- https://react.dev/blog/2024/04/25/react-19-upgrade-guide
- https://react.dev/learn/you-might-not-need-an-effect
- https://react.dev/learn/synchronizing-with-effects
- https://react.dev/learn/keeping-components-pure
- https://react.dev/learn/rendering-lists
- https://react.dev/learn/react-compiler
- https://react.dev/learn/react-compiler/installation
- https://react.dev/learn/creating-a-react-app
- https://react.dev/reference/eslint-plugin-react-hooks
- https://react.dev/community/versioning-policy
- https://vite.dev/guide/
- https://vite.dev/guide/cli
- https://eslint.org/docs/latest/use/configure/configuration-files
- https://eslint.org/docs/latest/use/getting-started
- https://oxc.rs/blog/2026-08-18-react-compiler-support
- https://oxc.rs/docs/guide/usage/linter/plugins
- https://oxc.rs/docs/guide/usage/linter/rules/react/rules-of-hooks
- https://oxc.rs/docs/guide/usage/linter/rules/react/exhaustive-deps
- https://github.com/oxc-project/oxc/issues/29823
- https://github.com/oxc-project/oxc/pull/29832
- https://github.com/oxc-project/oxc/pull/30954
- https://github.com/oxc-project/oxc/releases/tag/oxlint_v1.98.0
- https://react.dev/blog/2025/02/14/sunsetting-create-react-app
- https://vitest.dev/config/environment
- https://registry.npmjs.org/@react-router/dev
- https://reactrouter.com/start/modes
- https://testing-library.com/docs/react-testing-library/intro
- https://testing-library.com/docs/react-testing-library/setup
- https://testing-library.com/docs/user-event/intro
- https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts
