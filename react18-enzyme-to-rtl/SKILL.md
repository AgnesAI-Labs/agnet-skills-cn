---
name: react18-enzyme-to-rtl
name_ar: "الانتقال من Enzyme إلى RTL في React 18"
name_zh: "Enzyme 迁 RTL"
description_ar: "يوفر أنماط الترحيل الدقيقة من Enzyme إلى React Testing Library لترقيات React 18. استخدم هذه المهارة كلما دعت الحاجة إلى إعادة كتابة اختبارات Enzyme - shallow، وmount، وwrapper.find()، وwrapper.simulate()، وwrapper.prop()، وwrapper.state()، وwrapper.instance()، واستدعاءات configure/Adapter في Enzyme، أو أي ملف اختبار يستورد من enzyme. تغطي هذه المهارة خريطة API الكاملة وتحول الفلسفة من اختبار التنفيذ إلى اختبار السلوك. اقرأ هذه المهارة دائمًا قبل إعادة كتابة اختبارات Enzyme - لا تترجم APIs الخاصة بـ Enzyme بنسبة 1:1، فذلك ينتج اختبارات RTL هشة."
description: "Provides exact Enzyme → React Testing Library migration patterns for React 18 upgrades. Use this skill whenever Enzyme tests need to be rewritten - shallow, mount, wrapper.find(), wrapper.simulate(), wrapper.prop(), wrapper.state(), wrapper.instance(), Enzyme configure/Adapter calls, or any test file that imports from enzyme. This skill covers the full API mapping and the philosophy shift from implementation testing to behavior testing. Always read this skill before rewriting Enzyme tests - do not translate Enzyme APIs 1:1, that produces brittle RTL tests."
description_zh: "React 18 升级中 Enzyme 到 React Testing Library 的迁移：Enzyme 无 React 18 适配器，必须重写；覆盖 shallow/mount/find/simulate/state 的完整映射与从实现测试到行为测试的理念转变，切勿 1:1 直译。重写 Enzyme 测试时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Rewrite these Enzyme tests with RTL"
  - "Migrate the shallow tests first"
examples_zh:
  - "把这批 Enzyme 测试用 RTL 重写"
  - "先迁 shallow 那部分"
examples_ar:
  - "أعد كتابة اختبارات Enzyme هذه باستخدام RTL"
  - "رحّل اختبارات shallow أولًا"
author: GitHub
version: 1.0.0
tags:
  - react18
  - enzyme
  - to
  - rtl
  - development
license: MIT
---

# React 18 Enzyme → RTL Migration

Enzyme has no React 18 adapter and no React 18 support path. All Enzyme tests must be rewritten using React Testing Library.

## The Philosophy Shift (Read This First)

Enzyme tests implementation. RTL tests behavior.

```jsx
// Enzyme: tests that the component has the right internal state
expect(wrapper.state('count')).toBe(3);
expect(wrapper.instance().handleClick).toBeDefined();
expect(wrapper.find('Button').prop('disabled')).toBe(true);

// RTL: tests what the user actually sees and can do
expect(screen.getByText('Count: 3')).toBeInTheDocument();
expect(screen.getByRole('button', { name: /submit/i })).toBeDisabled();
```

This is not a 1:1 translation. Enzyme tests that verify internal state or instance methods don't have RTL equivalents - because RTL intentionally doesn't expose internals. **Rewrite the test to assert the visible outcome instead.**

## API Map

For complete before/after code for each Enzyme API, read:
- **`references/enzyme-api-map.md`** - full mapping: shallow, mount, find, simulate, prop, state, instance, configure
- **`references/async-patterns.md`** - waitFor, findBy, act(), Apollo MockedProvider, loading states, error states

## Core Rewrite Template

```jsx
// Every Enzyme test rewrites to this shape:
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import MyComponent from './MyComponent';

describe('MyComponent', () => {
  it('does the thing', async () => {
    // 1. Render (replaces shallow/mount)
    render(<MyComponent prop="value" />);

    // 2. Query (replaces wrapper.find())
    const button = screen.getByRole('button', { name: /submit/i });

    // 3. Interact (replaces simulate())
    await userEvent.setup().click(button);

    // 4. Assert on visible output (replaces wrapper.state() / wrapper.prop())
    expect(screen.getByText('Submitted!')).toBeInTheDocument();
  });
});
```

## RTL Query Priority (use in this order)

1. `getByRole` - matches accessible roles (button, textbox, heading, checkbox, etc.)
2. `getByLabelText` - form fields linked to labels
3. `getByPlaceholderText` - input placeholders
4. `getByText` - visible text content
5. `getByDisplayValue` - current value of input/select/textarea
6. `getByAltText` - image alt text
7. `getByTitle` - title attribute
8. `getByTestId` - `data-testid` attribute (last resort)

Prefer `getByRole` over `getByTestId`. It tests accessibility too.

## Wrapping with Providers

```jsx
// Enzyme with context:
const wrapper = mount(
  <ApolloProvider client={client}>
    <ThemeProvider theme={theme}>
      <MyComponent />
    </ThemeProvider>
  </ApolloProvider>
);

// RTL equivalent (use your project's customRender or wrap inline):
import { render } from '@testing-library/react';
render(
  <MockedProvider mocks={mocks} addTypename={false}>
    <ThemeProvider theme={theme}>
      <MyComponent />
    </ThemeProvider>
  </MockedProvider>
);
// Or use the project's customRender helper if it wraps providers
```
