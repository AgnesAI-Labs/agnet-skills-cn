# Svelte common failures

Grounded on 2026-12-12.

| Symptom | Cause | Fix | Confirm |
|---|---|---|---|
| `Cannot import ... into code that runs in the browser` with an import chain | A client module transitively imports a server-only module (see server-only module rules in `SKILL.md`) | Move the secret code behind a server-only boundary, or change the import to `import type` when only the type is needed | Rebuild; the chain in the message names the exact edge to cut |
| `` The `%rune%` rune is only available inside `.svelte` and `.svelte.js/ts` files `` | A rune such as `$state` is used in a plain `.js` or `.ts` file | Move the reactive logic into a `.svelte.js` or `.svelte.ts` module | `svelte-check` passes on the file |
| `` `%rune%` can only be used inside an effect `` | The rune runs in an event handler, after an `await`, or at module top level where no parent effect exists | Restructure so state is read and written in the handler, and wrap exception cases in `$effect.root` only when the docs call for it | The error names the rune and the call site |
| `Maximum update depth exceeded` | An `$effect` reads and writes the same state, or mutates an array it also reads | Compute the value with `$derived` instead; if the write is truly needed, read the dependency with `untrack` | The loop stops and the derived value settles without the effect |
| `` Updating state inside `$derived(...)`, `$inspect(...)` or a template expression is forbidden `` | A `$derived.by` body assigns to other state, splitting one derivation in two | Make every piece derived from the same source instead of assigning mid-derivation | The `state_unsafe_mutation` error no longer fires |
| `Hydration failed because the initial UI does not match` or `{@html ...} changed between server and client` | Server and client render different output: random values, dates, or browser-only branches during render | Render identical output on both sides; stash a client-only value, unset it, and restore it in `$effect` after mount | The warning disappears from the dev console on reload |
| `` Cannot use `%name%(...)` unless the `experimental.async` compiler option is `true` `` | An `await` expression or `$effect.pending()` is used without opting into `experimental.async` | Either enable the option in `vite.config.js` or rewrite without `await` in components; new code keeps it off per `SKILL.md` | `svelte-check` passes |
| `Keyed each block has duplicate key` or `` the key for item at index %index% was `%a%` but is now `%b%` `` | Two items share a key, or the key expression builds a fresh array or object per call | Key by a stable primitive id; never use the index or a newly allocated array | The list reorders without DOM churn |
| `` Could not `{@render}` a non-snippet value `` or `` Attempted to render a snippet without a `{@render}` block `` | A snippet value is interpolated as `{snippet}` instead of `{@render snippet()}`, or a parent passes a snippet where a plain value is expected | Render with `{@render snippet()}` and guard nullish snippets with `{@render snippet?.()}` | The markup renders instead of the function text |
| `Cross-site POST form submissions are forbidden` | A proxied deployment derives the wrong origin, so the origin check rejects legitimate posts | Set `paths.origin` or `ORIGIN` and forward `PROTOCOL_HEADER` and `HOST_HEADER` from the trusted proxy | The form posts with status 200 instead of 403 |
| `Context was not set in the current component or any of its ancestors` | `get` from `createContext()` runs with no ancestor calling `set` | Call `set` during an ancestor's initialization, before any `await` or effect | The component renders without throwing |

## Sources

- Client, server, and shared error texts: <https://svelte.dev/docs/svelte/runtime-errors>
- Warning texts and hydration repairs: <https://svelte.dev/docs/svelte/runtime-warnings>
- Server-only module boundary and error text: <https://svelte.dev/docs/kit/server-only-modules>
- CSRF options and proxy headers: <https://svelte.dev/docs/kit/@sveltejs-kit-vite> and <https://svelte.dev/docs/kit/adapter-node>
- `createContext` triplet and `set` timing: <https://svelte.dev/docs/svelte/svelte>
