---
name: test-audit
name_ar: "تدقيق الاختبارات"
name_zh: "测试资产审计"
description_ar: "كتابة الاختبارات أو تغييرها أو مراجعتها أو مسحها: رفض الأدلة المكررة أو المرتبطة بالتنفيذ، وإزالة الوصلات الإنتاجية المخصصة للاختبارات فقط."
description: "Writing/changing/reviewing/sweeping tests: reject duplicate or implementation-coupled proof; remove test-only production seams."
description_zh: "写、改、评审或清理测试时使用：拒绝重复或与实现耦合的证明，移除仅为测试而设的生产接缝；按归属批次清理低价值证明，不追删除数量。做测试资产审计时使用。"
category: content
category_name: Content Creation
category_name_zh: 内容创作
category_name_ar: "إنشاء المحتوى"
examples:
  - "Audit our tests for low-value assertions"
  - "Remove the test-only production seams"
examples_zh:
  - "审计一下测试里的低价值断言"
  - "把仅为测试留的生产接缝去掉"
examples_ar:
  - "دقّق اختباراتنا بحثًا عن تأكيدات منخفضة القيمة"
  - "أزل الوصلات الإنتاجية المخصصة للاختبارات فقط"
author: OpenClaw
version: 1.0.0
tags:
  - test
  - audit
  - content
  - openclaw
license: MIT
---

# Test Audit

- Audits: remove low-value proof in coherent owner batches; never chase deletion counts.
- Whole-subsystem campaign: read [CAMPAIGN.md](CAMPAIGN.md) first.

## Authoring gate

Before adding or changing a test, answer:

1. Protected observable behavior, invariant, or independent contract?
2. Credible regression that makes it fail?
3. Can the existing suite catch this defect? If a helper still passes with the
   caller broken, test through the caller. Extend rather than duplicate.
4. Export, flag, wrapper, injection hook with no production caller needed?
   Move proof to real boundary instead.

- Use [boundary and cost guide](../../../docs/help/testing/writing-tests.md).
- Regressions must fail pre-fix for intended reason, pass after repair; report
  unavailable baseline proof.
- Behavior-preserving refactors should not break test.

## Junk patterns

- Reject self-comparisons, copied inventories, source greps,
  implementation/call-shape assertions, duplicate contracts, test-only seams,
  subject-generated expected values, mocks supplying asserted behavior.
- Fixtures must not fabricate owner receipts/order or claim persistence path
  never writes.
- Negative controls must fail at intended guard; names must match exercised behavior.
- Auditing candidates: use [full checklist](references/audit.md#junk-patterns).

## Retention bar

- Keep independent API, SDK, protocol, config, migration, storage, security,
  platform, default, prompt-byte, generated-language, package, release,
  architecture, observable-ordering contracts. Static/slow ≠ disposable.
- Source inspection must survive identifier-only refactors and guard independent
  user-facing contract.
- Baseline failures may be bugs to repair, not tests to delete.

## Audit and validation

- Before audit edit: read [candidate evidence and workflow](references/audit.md#candidate-evidence);
  inspect full owners/callers/history; record remaining proof before deletion.
- Delete obsolete production seams with their tests.
- Follow [proof policy](../openclaw-testing/SKILL.md#proof-policy); preserve active
  Vitest checkouts; run owner/sibling proof + changed checks; then autoreview.
- Report causes, retained contracts, proof/cost, production versus test LOC,
  follow-ups. Commit/push/land only with task authority.
