# Svelte security

Grounded on 2026-12-12.

| Unsafe form | Safe form | Tool or flag that detects it |
|---|---|---|
| `{@html userMarkup}` with unsanitized input | Avoid `{@html}`; when markup is required, sanitize before render and keep the value identical on server and client | `svelte/no-at-html-tags` reports every `{@html}` use |
| Auth check matching `event.url.pathname.startsWith('/admin')` | Match `event.route.id` in the `handle` hook, which reflects the matched route instead of the raw URL | Review `handle` for pathname string checks (encoded paths like `/%61dmin` bypass `startsWith('/admin')`); test encoded paths against protected routes |
| Cookies or tokens read in universal `load` or component code | Read secrets only in server `load`, actions, and remote functions via `$app/env/private` and server-only modules | The secret appears in the client bundle output |
| Private variable declared without protection and imported into client code | Keep `public: true` off in `src/env.ts` and import from `$app/env/private` | Build-time server-only import error (note Vitest disables illegal-import detection when `process.env.TEST === 'true'`) |
| Form posts accepted from any origin | Keep the default CSRF origin check on and add only fully trusted origins to `csrf.trustedOrigins` | Cross-origin posts are rejected with `Cross-site POST form submissions are forbidden` in production |
| App served without a content security policy | Set `csp.directives` in the SvelteKit plugin options (`mode: 'auto'` uses hashes for prerendered pages and nonces for dynamic ones) and use `%sveltekit.nonce%` for hand-written scripts | Missing policy is visible in response headers (or `<meta http-equiv>` on prerendered pages); SvelteKit forbids nonces on prerendered pages, and direct Svelte `render()` calls throw `invalid_csp` if both `csp.nonce` and `csp.hash: true` are set |
| Form action returning the submitted password back to the page | Return only safe fields with `fail(400, { email, missing: true })`; never echo secrets | Review of the `fail` payload; sensitive values never appear in `form` |
| Authorizing a remote call from `route`, `params`, or `url` (which can be manipulated in `form`/`command` calls or in `handle`) | Read identity server-side inside each protected remote function via `getRequestEvent()` and `locals`, rejecting with `redirect(303, '/login')` in `query`/`form` or `error(401)` in `command` | Accessing `route`, `params`, or `url` inside `query` throws immediately; auth checks in `handle` alone do not guard every caller, and validation failures return 400 via `handleError` with `kind: 'validation'` |
| `<svelte:element this={userTag}>` with unconstrained input | Constrain `this` to an allowlist of tag names before render | Invalid names fail at runtime with `dynamic_element_invalid_tag` instead of rendering |
| Session lookup stored in `event.locals` once and trusted forever | Revalidate in `handle` on every request and refresh `event.locals.user` when an action sets or deletes the session cookie | Stale-session bugs surface as `page.data.user` disagreeing with the cookie after login or logout |
| Auth check in the handle hook assumed to protect every response | Remember prerendered pages and static assets are served without invoking handle, so guard them separately | Request a prerendered route and a static asset without credentials; both bypass the guard |
| Putting an auth guard only in `+layout.server.js` `load` | Guard multiple routes in `handle` or enforce route checks directly inside each `+page.server.js` `load` | Layout `load` does not rerun on every client navigation between child routes, and child `+page.server.js` runs concurrently unless it calls `await parent()` |
| Setting `PROTOCOL_HEADER`, `HOST_HEADER`, or `ADDRESS_HEADER` without a trusted reverse proxy, or reading the left-most `X-Forwarded-For` IP | Enable forwarded headers only behind a trusted proxy and set `XFF_DEPTH` to the exact trusted-proxy count so `event.getClientAddress()` reads from the right | Send forged `x-forwarded-host`, `x-forwarded-proto`, or `x-forwarded-for` headers directly to the server and verify they are ignored |
| External `<a href={url} target="_blank">` without `rel="noopener noreferrer"` | Add `rel="noopener noreferrer"` to `target="_blank"` links | `svelte/no-target-blank` ESLint rule |

## Sources

- `{@html}` XSS rule: <https://sveltejs.github.io/eslint-plugin-svelte/rules/no-at-html-tags/>
- Route-id auth checks, session handling, and public-route guards: <https://svelte.dev/docs/kit/auth>
- Server-only modules and the import error: <https://svelte.dev/docs/kit/server-only-modules>
- Environment variable declaration and public flags: <https://svelte.dev/docs/kit/environment-variables>
- CSRF options and CSP directives: <https://svelte.dev/docs/kit/@sveltejs-kit-vite>
- Validation errors and `fail` payloads: <https://svelte.dev/docs/kit/form-actions> and <https://svelte.dev/docs/kit/errors>
- Remote function auth and validation: <https://svelte.dev/docs/kit/remote-functions>
- `dynamic_element_invalid_tag` text: <https://svelte.dev/docs/svelte/runtime-errors>
- Layout `load` authentication implications: <https://svelte.dev/docs/kit/load>
- Trusted reverse proxy headers and `XFF_DEPTH`: <https://svelte.dev/docs/kit/adapter-node>
- `handle` remote-function request caveats and `handleError` kinds: <https://svelte.dev/docs/kit/hooks>
- `target="_blank"` rule: <https://sveltejs.github.io/eslint-plugin-svelte/rules/no-target-blank/>
