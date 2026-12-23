---
name: block-kit
name_ar: "Slack Block Kit"
name_zh: "Slack Block Kit"
description_ar: "تُستخدم بشكل استباقي لردود Slack المنظمة أو التفاعلية، وعند طلب إنشاء أو التحقق من JSON الأصلي لـ Slack Block Kit."
description: Use proactively for structured or interactive Slack replies, and when asked to author or validate native Slack Block Kit JSON.
description_zh: "在 Slack 回复需要结构化或可交互时主动使用，编写和校验原生 Slack Block Kit JSON，让消息更原生、可一键跟进。需要在 Slack 里发富消息时使用。"
category: productivity
category_name: Office Productivity
category_name_zh: 办公效率
category_name_ar: "إنتاجية المكتب"
examples:
  - "Build a Block Kit layout for this report"
  - "Validate this Slack block JSON"
examples_zh:
  - "给这份报告做一个 Block Kit 布局"
  - "校验一下这段 Slack 区块 JSON"
examples_ar:
  - "ابنِ تخطيط Block Kit لهذا التقرير"
  - "تحقق من JSON كتلة Slack هذا"
author: OpenClaw
version: 1.0.0
tags:
  - block
  - kit
  - productivity
  - openclaw
license: MIT
---

# Slack Block Kit

Make useful Slack replies feel native. When structure or one-click follow-up improves the outcome, send a rich message without waiting for the user to ask for Block Kit.

## Choose the surface

Use a `presentation` when the reply has at least one of these shapes:

- a decision, confirmation, or next action that belongs on buttons or a select
- a status, comparison, report, or plan that scans better as titled sections, a table, or a chart
- important context that should be visually separated from the primary result

Use plain text for short answers and casual conversation where structure adds no value.

## Send the result

For a reply in Slack, call the `message` tool with `action: "send"` and a portable `presentation`. The Slack plugin renders it as native Block Kit. Use the exact schema exposed by the current tool; supported block types can include `text`, `context`, `divider`, `buttons`, `select`, `chart`, and `table`.

- Put the outcome first. Keep titles, labels, and context concise.
- Give interactive controls real follow-up semantics. Use typed `callback` actions for conversational choices and `url` for an external destination. Do not use generic `command` actions for Slack controls; Slack renders them as text fallback rather than clickable controls.
- Include a useful `message` fallback that preserves the meaning without the rich layout.
- After the visible send succeeds, do not repeat the same content in the final response.

A control is complete only when its value is self-contained enough for the next agent turn to understand and act on. When an interaction returns, acknowledge the choice visibly and continue the requested workflow.

## Native Block Kit authoring

When the user is building a Slack app or explicitly requests raw Block Kit JSON, read [the adapted official Block Kit guide](references/official-block-kit.md) in full. For common message, modal, and App Home layouts, also read [the official patterns](references/official-common-patterns.md).

Follow the adapted guide's live-documentation and `blocks.validate` workflow for native JSON. Do not pass native Slack blocks to OpenClaw's `presentation` field; the plugin owns that conversion.
