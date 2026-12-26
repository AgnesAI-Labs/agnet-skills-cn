---
name: "ship-web-games"
name_zh: "船网页游戏"
description: "Package, deploy, and verify a playable Three.js or web game. Use for release builds, asset delivery, private/public deployment, production smoke tests, browser proof, release notes, rollback readiness, and cleanup of temporary QA resources."
description_zh: "打包、部署和验证可玩的 Three.js 或网页游戏。用于发布版本、资产交付、私有/公共部署、生产冒烟测试、浏览器验证、发行说明、回滚准备以及临时 QA 资源的清理。"
author: "MengTo"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "ship"
  - "web"
  - "games"
  - "development"
examples:
  - "Use ship web games for this task"
  - "Help me apply ship web games to my current project"
examples_zh:
  - "使用船网页游戏处理此任务"
  - "帮助我将船网页游戏应用到当前项目中"
---

# Ship Web Games

Release only a verified commit and prove the deployed game, not merely the local build.

## Release sequence

1. Confirm the exact integration commit and preserve unrelated work.
2. Run focused tests, lint/type checks, production build, and diff checks.
3. Package and deploy the exact validated commit.
4. Poll deployment status and open the production game in the repository-approved browser.

## Production proof

Verify load, first input, one combat or core interaction, assets, save/settings if applicable, responsive view, console health, and representative performance. Report the deployed state separately from local readiness.

## Finish cleanly

Record release evidence and rollback target. Close temporary dev servers, benchmarks, and QA tabs once no longer needed; do not terminate resources owned by another active task.
