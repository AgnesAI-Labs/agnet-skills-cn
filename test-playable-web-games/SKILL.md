---
name: "test-playable-web-games"
name_zh: "测试可玩的网页游戏"
description: "Test a playable browser game end to end with deterministic fixtures and real browser evidence. Use for gameplay QA, regression testing, controls, accessibility, responsive/mobile testing, save flows, console checks, performance smoke tests, and release verification."
description_zh: "使用确定性的装置和真实的浏览器证据来端到端测试可玩的浏览器游戏。用于游戏质量检查、回归测试、控件、可访问性、响应式/移动测试、保存流程、控制台检查、性能冒烟测试和发布验证。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "test"
  - "playable"
  - "web"
  - "games"
  - "development"
examples:
  - "Use test playable web games for this task"
  - "Help me apply test playable web games to my current project"
examples_zh:
  - "使用测试可玩的网页游戏处理此任务"
  - "帮助我将测试可玩的网页游戏应用到当前项目中"
---

# Test Playable Web Games

Combine deterministic tests with short real playthroughs. Do not treat a green build as gameplay proof.

## Start with a test matrix

Map the player journey: launch, new game, controls, core action, enemy encounter, reward, inventory/progression, save/continue, loss/retry, pause, settings, and completion. Add device variants for desktop keyboard/mouse, touch portrait, touch landscape, and reduced motion.

## Prefer deterministic review states

Create seedable fixtures, debug routes, or query parameters for combat phase, inventory loadout, boss phase, tutorial step, save migration, low health, and error states. Test important transitions directly rather than grinding through the campaign.

## Verify the player experience

Use the repository-approved browser surface and honor local browser restrictions. Confirm screen-visible feedback after each meaningful action: control response, target state, damage/resource state, UI update, and navigation. Inspect console warnings/errors and sample performance only on a representative live scene.

## Report actionable evidence

Record reproduction steps, expected versus actual result, severity, device/viewport, and the shortest useful proof. Separate new regressions from pre-existing baseline issues. After testing, close idle browser pages, dev servers, and benchmarks while leaving active task resources alone.
