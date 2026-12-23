---
name: playwright-generate-test
name_ar: "توليد اختبار Playwright"
name_zh: "Playwright 生成测试"
description_ar: "ولّد اختبار Playwright بناءً على سيناريو باستخدام Playwright MCP."
description: Generate a Playwright test based on a scenario using Playwright MCP
description_zh: "基于给定场景用 Playwright MCP 生成测试：按规定的探索步骤走完后再产出测试代码。要把场景变成自动化测试时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Generate a Playwright test for this scenario"
  - "Turn the login flow into an automated test"
examples_zh:
  - "按这个场景生成一个 Playwright 测试"
  - "把登录流程写成自动化用例"
examples_ar:
  - "ولّد اختبار Playwright لهذا السيناريو"
  - "حوّل تدفق تسجيل الدخول إلى اختبار آلي"
author: GitHub
version: 1.0.0
tags:
  - playwright
  - generate
  - test
  - development
  - github
license: MIT
---

# Test Generation with Playwright MCP

Your goal is to generate a Playwright test based on the provided scenario after completing all prescribed steps.

## Specific Instructions

- You are given a scenario, and you need to generate a playwright test for it. If the user does not provide a scenario, you will ask them to provide one.
- DO NOT generate test code prematurely or based solely on the scenario without completing all prescribed steps.
- DO run steps one by one using the tools provided by the Playwright MCP.
- Only after all steps are completed, emit a Playwright TypeScript test that uses `@playwright/test` based on message history
- Save generated test file in the tests directory
- Execute the test file and iterate until the test passes
