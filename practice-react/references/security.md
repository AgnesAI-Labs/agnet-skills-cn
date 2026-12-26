# React security

Grounded on 2026-12-12.

Read this when the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses.

| Unsafe form | Safe form | Detector |
| --- | --- | --- |
| `dangerouslySetInnerHTML={{ __html: userInput }}` with raw user text <https://react.dev/reference/react-dom/components/common> | Sanitize with an allowlist sanitizer, or render text as a child so React escapes it; pass only typed `TrustedHTML` for trusted markup | Code review of every `dangerouslySetInnerHTML` call site; the docs warn it risks XSS when the HTML is not trusted. |
| `ref.current.innerHTML = userInput` to inject markup imperatively | `dangerouslySetInnerHTML` with sanitized `TrustedHTML`, or a text child, so the Trusted Types policy still validates the value <https://react.dev/blog/2026/09/09/react-19-3> | `Content-Security-Policy: require-trusted-types-for 'script'` rejects raw strings at the sink in a hardened browser. |
| `VITE_API_SECRET=...` read on the client for a private key | Keep the secret on a backend or serverless endpoint and call it from the client; client `VITE_` values ship in the bundle <https://vite.dev/guide/env-and-mode> | `vite build` output plus a search of the client bundle for the secret value. |
| `preload(url)` for a user-supplied URL without integrity | `preload(url, { as: "script", integrity: hash, nonce: cspNonce })` and allowlist the host <https://react.dev/reference/react-dom/preload> | CSP violation reports and network-panel host review for unexpected origins. |
| Masking wrong markup with `suppressHydrationWarning` on user content | Restrict the flag to one static element such as a timestamp, and fix server and client output to match <https://react.dev/reference/react-dom/client/hydrateRoot> | Development hydration warnings return when the flag is removed from the user-content element. |

```jsx
function Bio({ text }) {
  return <p>{text}</p>;
}
```

```jsx
import { preload } from 'react-dom';

function AppRoot() {
  preload("https://example.com/font.woff2", { as: "font" });
  return null;
}
```

## Sources

- `dangerouslySetInnerHTML` XSS warning: <https://react.dev/reference/react-dom/components/common>
- Trusted Types passthrough behavior: <https://react.dev/blog/2026/09/09/react-19-3>
- `VITE_` exposure and secret warning: <https://vite.dev/guide/env-and-mode>
- `preload` options including `integrity` and `nonce`: <https://react.dev/reference/react-dom/preload>
- `suppressHydrationWarning` one-level escape hatch: <https://react.dev/reference/react-dom/client/hydrateRoot>
