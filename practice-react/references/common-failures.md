# React common failures

Grounded on 2026-12-12.

Read this when a build, test, or run fails and the cause is not yet known.

| Symptom | Cause | Fix and confirm |
| --- | --- | --- |
| `Text content does not match` or `Hydration failed` in development | Server and client rendered different HTML, often a timestamp or a browser-only read during render <https://react.dev/reference/react-dom/client/hydrateRoot> | Render timestamps behind `suppressHydrationWarning` (its limits are in `security.md`), move browser reads into an Effect with a two-pass `isClient` flag, and re-run the dev server to confirm the warning is gone. |
| `HydrateRoot` output flashes then renders from scratch | `root.render` was called before hydration finished, which switches the root to client rendering <https://react.dev/reference/react-dom/client/hydrateRoot> | Wait for hydration to complete before the first `root.render`, or split the update into a later tick; confirm the server HTML stays in place on reload. |
| `Hooks can only be called inside the body of a function component` | A hook runs in a loop, a condition, an event handler, or a nested function, or the app has two copies of React <https://react.dev/warnings/invalid-hook-call-warning> | Move the hook to the top level of the component or custom hook, then run `npm ls react` and keep one copy; confirm with `eslint .` under the hooks preset. |
| `use` warning about incorrect conditional use | React 19.3 warns when `use` is called in a conditional in a way React flags (pull 37104); the 19.3 post says `use` may be called in a conditional or after an early return, so the warning marks one misuse, not every conditional <https://react.dev/blog/2026/09/09/react-19-3> | Read the component named in the warning and remove the conditional around the `use` call it flags; confirm the warning no longer prints in development. The exact trigger in pull 37104 is unconfirmed on 2026-12-12. |
| `import.meta.env.API_URL` is `undefined` on the client | Only variables prefixed with `VITE_` are exposed to client source <https://vite.dev/guide/env-and-mode> | Rename the public value to `VITE_API_URL`; confirm with `vite build` and a search of the client bundle. |
| Double fetch or double subscription only in development | StrictMode intentionally double-invokes Effects to surface missing cleanup <https://react.dev/reference/react/StrictMode> | Return a cleanup function that aborts the fetch or unsubscribes, and confirm the second run cleans the first in the dev log. |
| Ref callback fires with `null` on every re-render | An inline `(node) => {...}` callback is a new function each render, so React detaches and reattaches it <https://react.dev/reference/react-dom/components/common> | Return a cleanup function from the callback or stabilize the callback; confirm the attach log runs once per mount in development. |

```sh
npm ls react
timeout 120 pnpm exec eslint .
timeout 300 pnpm exec vite build
```

## Sources

- Hydration mismatch causes and the one-level escape hatch: <https://react.dev/reference/react-dom/client/hydrateRoot>
- Rules of Hooks and duplicate React: <https://react.dev/warnings/invalid-hook-call-warning>
- Conditional `use` warning: <https://react.dev/blog/2026/09/09/react-19-3>
- `VITE_` prefix and secret warning: <https://vite.dev/guide/env-and-mode>
- StrictMode double Effects and ref callbacks: <https://react.dev/reference/react/StrictMode>
- Ref callback cleanup semantics: <https://react.dev/reference/react-dom/components/common>
