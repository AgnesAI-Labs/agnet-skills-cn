---
name: channel-message-flows
name_ar: "تدفقات رسائل القنوات"
name_zh: "频道消息验证"
description_ar: "التحقق من تسلسل تسليم مسودات Telegram والنهائي في QA Lab باستخدام QA Channel أو Crabline Telegram."
description: Verify Telegram draft and final delivery sequencing in QA Lab with QA Channel or Crabline Telegram.
description_zh: "在 QA Lab 中用 QA Channel 或 Crabline Telegram 验证 Telegram 草稿与最终消息的投递时序。验证消息通道投递行为时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Verify Telegram draft delivery order"
  - "Run the channel QA flow"
examples_zh:
  - "验证一下 Telegram 草稿的投递顺序"
  - "跑一遍频道消息的 QA 流程"
examples_ar:
  - "تحقق من ترتيب تسليم مسودات Telegram"
  - "شغّل تدفق اختبار القناة"
author: OpenClaw
version: 1.0.0
tags:
  - channel
  - message
  - flows
  - development
  - openclaw
license: MIT
---

# Channel Message Flows

Use this from the OpenClaw repo root to run the QA Lab evidence for Telegram
draft/final delivery sequencing. The behavior is owned by one transport-native
QA flow that can run through QA Channel or Crabline Telegram.

## QA Scenario

Run the scenario through QA Lab:

```bash
OPENCLAW_BUILD_PRIVATE_QA=1 node scripts/run-node.mjs qa suite \
  --provider-mode mock-openai \
  --scenario channel-message-flows \
  --channel-driver qa-channel
```

Run the same YAML through the real Telegram plugin against Crabline's local
provider server:

```bash
OPENCLAW_BUILD_PRIVATE_QA=1 node scripts/run-node.mjs qa suite \
  --provider-mode mock-openai \
  --scenario channel-message-flows \
  --channel-driver crabline \
  --channel telegram
```

## References

- `qa/scenarios/channels/channel-message-flows.yaml`
- `extensions/qa-channel/src/inbound.ts`
- `extensions/qa-lab/src/qa-transport.ts`
- `extensions/qa-lab/src/crabline-transport.ts`
- `extensions/telegram/src/draft-stream.ts`

A passing run observes at least one preview followed by the settled final marker. Record which driver passed: QA Channel alone does not prove Telegram plugin delivery.

The scenario covers `channels.streaming` as primary evidence and
`runtime.delivery` as secondary evidence.
