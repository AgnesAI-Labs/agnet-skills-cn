---
name: testcafe-skill
name_ar: "أتمتة TestCafe"
description: >-
  Generates TestCafe automation tests in JavaScript or TypeScript. Supports
  local and TestMu AI cloud. Triggers on: "TestCafe", "test cafe",
  "fixture/test".
author: TestMu AI
version: '1.0'
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - testcafe
  - skill
examples:
  - Use testcafe skill for this task
  - Help me apply testcafe skill to my current project
name_zh: "TestCafe 自动化测试"
description_ar: "يولّد اختبارات أتمتة TestCafe بلغة JavaScript أو TypeScript. يدعم البيئة المحلية وسحابة TestMu AI. يُفعَّل عند: «TestCafe»، «test cafe»، «fixture/test»."
description_zh: >-
  用 JavaScript 或 TypeScript 生成 TestCafe 自动化测试，支持本地运行和 TestMu AI 云端，涵盖选择器、Page Model、fixture 与 test 等核心模式。
examples_zh:
  - "帮我用 TestCafe 写一个登录页面的端到端测试，用 Page Model 组织"
  - "把这段 TestCafe 测试配置成在 TestMu AI 云端并行运行"
examples_ar:
  - "استخدم أتمتة TestCafe لهذه المهمة"
  - "ساعدني في تطبيق أتمتة TestCafe على مشروعي الحالي"
---

# TestCafe Automation Skill

## Core Patterns

### Basic Test

```javascript
import { Selector } from 'testcafe';

fixture('Login').page('https://example.com/login');

test('Login with valid credentials', async t => {
    await t
        .typeText('#username', 'user@test.com')
        .typeText('#password', 'password123')
        .click('button[type="submit"]')
        .expect(Selector('.dashboard').exists).ok();
});
```

### Selectors

```javascript
const submitBtn = Selector('button').withText('Submit');
const listItems = Selector('.item').count;
const nthItem = Selector('.item').nth(2);
const filtered = Selector('.item').withAttribute('data-status', 'active');
```

### Page Model

```javascript
import { Selector, t } from 'testcafe';

class LoginPage {
    constructor() {
        this.usernameInput = Selector('#username');
        this.passwordInput = Selector('#password');
        this.submitButton = Selector('button[type="submit"]');
    }
    async login(username, password) {
        await t
            .typeText(this.usernameInput, username)
            .typeText(this.passwordInput, password)
            .click(this.submitButton);
    }
}
export default new LoginPage();
```

### TestMu AI Cloud

See [reference/cloud-integration.md](reference/cloud-integration.md) for full cloud setup and [shared/testmu-cloud-reference.md](../shared/testmu-cloud-reference.md) for capabilities.

```bash
export LT_USERNAME=your_username
export LT_ACCESS_KEY=your_key
npx testcafe "lambdatest:Chrome@latest:Windows 11" tests/
```

### Anti-Patterns

| Bad | Good | Why |
|-----|------|-----|
| `await t.wait(5000)` | Smart assertions with timeout | Arbitrary delays |
| Deep CSS selectors | `Selector().withText()` | Fragile |
| No error screenshots | `t.takeScreenshot()` on failure | Missing debug info |

## Quick Reference

| Task | Command |
|------|---------|
| Run all | `npx testcafe chrome tests/` |
| Run headless | `npx testcafe chrome:headless tests/` |
| Run specific | `npx testcafe chrome tests/login.js` |
| Multiple browsers | `npx testcafe chrome,firefox tests/` |
| Live mode | `npx testcafe chrome tests/ --live` |
| Screenshot | `await t.takeScreenshot()` |
| Resize | `await t.resizeWindow(1280, 720)` |

## Deep Patterns

For advanced patterns, debugging guides, CI/CD integration, and best practices,
see `reference/playbook.md`.
