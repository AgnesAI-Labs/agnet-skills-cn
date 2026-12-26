# Svelte practices

Grounded on 2026-12-12.

Read this file only when the task reviews existing code or designs a public API. Everyday writing rules stay in `SKILL.md`.

| Bad practice | Best practice | Failure the bad form causes |
|---|---|---|
| Running user-interaction logic inside `$effect` | Put the code directly in the event handler or a function binding; reserve `$effect` for syncing with external systems | The effect subscribes to unrelated state and reruns on updates that have nothing to do with the interaction |
| Marking data `$state` that never drives a template, `$derived`, or `$effect` | Leave it a plain variable; reserve `$state` for data the template actually tracks | Every access pays proxy overhead, and `console.log` of the proxy shows the proxy target instead of the value |
| Mutating a prop object inside a child component without the parent opting in | Mark the prop `$bindable()`, or send changes up through a callback prop | The mutation warning `ownership_invalid_mutation` fires, and ownership of the value becomes untraceable at scale |
| Keeping per-user data in a module-level variable, for example `let user` in `+page.server.js` | Authenticate each request through cookies, persist to a database, and pass state down as `data` or through context | One visitor's secret leaks to the next visitor because the server module is shared across requests |
| Writing to a store or shared variable inside a `load` function | Return the data from `load` and read it via `data` or `page.data` | `load` stops being pure, one user's data lands in another user's view, and navigation caching becomes unpredictable |
| Computing page values once from `data` with a plain `let`, for example `let words = data.text.split(' ')` | Derive them: `let words = $derived(data.text.split(' '))` | After client-side navigation the component is reused, `data` updates, and the plain value stays stale |
| Passing a plain value through context (`createContext` or `setContext`) and expecting children to track later changes | Pass a function that reads the state, so context access stays reactive | Children keep rendering the first value; updates made during SSR never reach already-rendered parents |
| Copying a prop into a plain `let` once at the top of a component | Derive values that depend on props with `$derived`, since props change over time | The display freezes on the first prop value after the parent updates |
| Exporting a remote `query` that takes an unchecked argument | Validate the argument with a Standard Schema library such as `valibot` before touching the database | The query exposes an HTTP endpoint, so any caller on the network can send a mistyped or hostile argument |
| Syncing state into a third-party widget with `$effect` when the sync is local to one element | Use `{@attach}` (with `Attachment` types and helpers in `svelte/attachments`) for element-scoped sync | The effect subscribes to more state than the element needs and reruns on unrelated updates |

## Sources

- `$state`, `$derived`, `$effect`, props, and event handlers: <https://svelte.dev/docs/svelte/best-practices>
- Shared server state, pure `load`, context, and derived page values: <https://svelte.dev/docs/kit/state-management>
- Remote function argument validation: <https://svelte.dev/docs/kit/remote-functions>
- `{@attach}` guidance: <https://svelte.dev/docs/svelte/@attach>
- Warning texts (`ownership_invalid_mutation`): <https://svelte.dev/docs/svelte/runtime-warnings>
