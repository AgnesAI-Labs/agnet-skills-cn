# React practices

Grounded on 2026-12-12.

These rows apply when the task reviews existing code or designs a public API. Forms used on every task stay in `SKILL.md`.

| Bad practice | Best practice | Failure the bad form causes |
| --- | --- | --- |
| Mutating props or state in place such as `items.push(x)` during render | Treat render as pure and produce a new value such as `setItems(prev => [...prev, x])` <https://react.dev/reference/eslint-plugin-react-hooks> <https://react.dev/reference/react/StrictMode> | StrictMode double render shows the mutation twice and later renders see corrupted state; the `immutability` lint reports the mutation. |
| Reading or writing a ref while rendering | Read refs in event handlers and synchronize in Effects; refs are for values React does not render <https://react.dev/reference/eslint-plugin-react-hooks> <https://react.dev/learn/synchronizing-with-effects> | Render output depends on commit timing and tears on re-render; the `refs` lint reports render-time ref access. |
| Defining a hook or component inside another component or inside a factory called during render | Move the factory to module scope or write a top-level custom hook <https://react.dev/reference/eslint-plugin-react-hooks> <https://react.dev/warnings/invalid-hook-call-warning> | State resets on every render and hook order breaks; the `component-hook-factories` and `rules-of-hooks` lints report the nesting. |
| Assigning a module-level variable during render | Derive the value in render from props and state, or move the write into an Effect or handler <https://react.dev/reference/eslint-plugin-react-hooks> | Concurrent renders race on the shared variable; the `globals` lint reports render-time global writes. |
| Wrapping child JSX in `try` and `catch` to catch render errors | Place an error boundary above the subtree and keep `try` for event and Effect code <https://react.dev/reference/eslint-plugin-react-hooks> | `try` around children never catches their errors the way a boundary does, so the tree unmounts; the `error-boundaries` lint reports child-error `try` blocks. |
| `useMemo(() => { compute(); })` with no returned value | Return the value from the callback or remove the memo and let the compiler own it <https://react.dev/reference/eslint-plugin-react-hooks> | The memo caches `undefined` and hides the missing return; the `use-memo` lint reports callbacks without a return. |
| Rendering `Date.now()`, `Math.random()`, or a counter read directly in the component body | Pass the value in as a prop or read it in an Effect or handler <https://react.dev/reference/react/StrictMode> <https://react.dev/reference/eslint-plugin-react-hooks> | Double render in development shows different output and hydration mismatches in production; the `purity` lint reports known-impure calls in render. |

```jsx
function Cart({ items }) {
  const count = items.length;
  return <p>{count} items</p>;
}
```

```jsx
function CartTotal({ items }) {
  const total = items.reduce((sum, item) => sum + item.price, 0);
  return <p>Total: {total}</p>;
}
```

## Sources

- Recommended lints and what each reports: <https://react.dev/reference/eslint-plugin-react-hooks>
- Rules of Hooks and duplicate React: <https://react.dev/warnings/invalid-hook-call-warning>
- Double render, double Effects, and ref callbacks: <https://react.dev/reference/react/StrictMode>
- Effects versus events: <https://react.dev/learn/synchronizing-with-effects>
