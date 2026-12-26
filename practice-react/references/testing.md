# React testing

Grounded on 2026-12-12.

Read this when the task writes or repairs tests.

| Tool | Exact command | Use it for |
| --- | --- | --- |
| Unit run | `timeout 600 pnpm exec vitest run` <https://react.dev/reference/react/StrictMode> | The component suite in CI. |
| Hook lint on tests | `timeout 120 pnpm exec eslint tests/` <https://react.dev/reference/eslint-plugin-react-hooks> | Hook misuse inside test helpers and custom render functions. |
| SSR markup test | `hydrateRoot(document.getElementById('root'), <App />)` against server HTML <https://react.dev/reference/react-dom/client/hydrateRoot> | Whether server output and client render match for the route under test. |

Test smells specific to this stack:

- Querying by test id or `container.querySelector` for text a user reads; query the way a user finds elements, by label text or button text, and keep `data-testid` as the escape hatch <https://testing-library.com/docs/react-testing-library/intro>.
- Creating the `userEvent` instance or rendering inside a `before` hook; call `userEvent.setup()` and `render` inside the test itself or a per-test setup function <https://testing-library.com/docs/user-event/intro>.
- Calling `userEvent` direct APIs such as `userEvent.click()` in new tests; use the instance from `userEvent.setup()` and its methods instead <https://testing-library.com/docs/user-event/intro>.
- Asserting server-rendered output with `createRoot` on server HTML; use `hydrateRoot` for that case since `createRoot` on existing server HTML is unsupported <https://react.dev/reference/react-dom/client/hydrateRoot>.
- A test that passes alone and fails with others because an Effect subscribes twice under StrictMode; assert the cleanup unsubscribes and the second run cleans the first <https://react.dev/reference/react/StrictMode>.

```jsx
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { expect, test, vi } from 'vitest';

function SignupForm({ onSubmit }) {
  return (
    <form onSubmit={(event) => { event.preventDefault(); onSubmit(new FormData(event.currentTarget).get('email')); }}>
      <input name="email" aria-label="Email" />
      <button>Submit</button>
    </form>
  );
}

test('submits the typed email', async () => {
  const user = userEvent.setup();
  const onSubmit = vi.fn();
  render(<SignupForm onSubmit={onSubmit} />);
  await user.type(screen.getByLabelText('Email'), 'ada@example.com');
  await user.click(screen.getByRole('button', { name: /submit/i }));
  expect(onSubmit).toHaveBeenCalledWith('ada@example.com');
});
```

## Sources

- Guiding principle and `data-testid` escape hatch: <https://testing-library.com/docs/react-testing-library/intro>
- `userEvent.setup()` placement and instance methods: <https://testing-library.com/docs/user-event/intro>
- `hydrateRoot` versus `createRoot` for server HTML: <https://react.dev/reference/react-dom/client/hydrateRoot>
- StrictMode double Effects and cleanup: <https://react.dev/reference/react/StrictMode>
- Hooks lint preset: <https://react.dev/reference/eslint-plugin-react-hooks>
