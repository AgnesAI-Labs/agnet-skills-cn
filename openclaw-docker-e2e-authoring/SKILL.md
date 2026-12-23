---
name: openclaw-docker-e2e-authoring
name_ar: "تأليف اختبارات Docker E2E في OpenClaw"
name_zh: "Docker E2E 通道编写"
description_ar: "ألّف مسارات OpenClaw لاختبارات Docker E2E ومسارات Docker للمزودين المباشرين."
description: Author OpenClaw Docker E2E and live provider Docker lanes.
description_zh: "编写 OpenClaw 的 Docker E2E、发布路径 Docker 测试与真实供应商 Docker 验证通道：先选对通道再动手。要加或改 Docker E2E 时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Add a Docker E2E lane for this flow"
  - "Author the live-provider Docker proof"
examples_zh:
  - "给这个流程加一条 Docker E2E 通道"
  - "写一个真实供应商的 Docker 验证"
examples_ar:
  - "أضف مسار Docker E2E لهذا التدفق"
  - "ألّف إثبات Docker للمزود المباشر"
author: OpenClaw
version: 1.0.0
tags:
  - openclaw
  - docker
  - e2e
  - authoring
  - development
license: MIT
---

# OpenClaw Docker E2E Authoring

Use this when adding or changing Docker E2E lanes, release-path Docker tests,
or live-provider Docker proof.

## Lane Choice

- Deterministic Docker: fake the dependency/server and assert the exact runtime
  contract crossing the boundary.
- Live Docker: use real provider credentials/model only when user-visible
  behavior needs the real service.
- Prefer both when they prove different risks: deterministic for byte/payload
  routing, live for actual provider behavior.

## Authoring Rules

- Test-only helpers live in `test/helpers` or `scripts/e2e/lib/<lane>/`, not
  `src/**`, unless production imports them.
- Package-installed app runs from `/app`; mount only explicit harness/helper
  paths read-only.
- Fake servers should log boundary requests as JSONL and clients should assert
  the real dependency payload, not just process success.
- Add the package script and `scripts/lib/docker-e2e-scenarios.mts` lane in the
  same change.
- If a lane installs a plugin from npm, default the spec via env so published
  and local override paths are both testable.

## Media And Vision

- Expected answer must exist only in pixels or provider output being tested.
- Use neutral filenames, neutral prompts, and no metadata leaks.
- Random bitmap/OCR tokens reuse the repo OCR-safe alphabet `24567ACEF` unless
  the test owns a stronger glyph set.
- Make the expected answer unique per run when proving real image
  understanding.

## `chat.send` E2E

- Require `chat.send` to return `status: "started"` and a string `runId`.
- Wait for completion with `agent.wait`.
- Assert final user-visible text via `chat.history` when event ordering is not
  the behavior under test.
- Keep originating channel/account metadata only when the bug path needs queued
  inbound/channel context.

## Verification

Run the smallest proof that covers the touched lane:

```bash
pnpm exec oxfmt --write <changed files>
node --check <new .mjs files>
bash -n <new .sh files>
node scripts/run-vitest.mjs test/scripts/docker-e2e-plan.test.ts
pnpm test:docker:<lane>
```

For real-provider lanes, run the matching live Docker script after deterministic
Docker is green. Finish with `$autoreview` before commit/PR.
