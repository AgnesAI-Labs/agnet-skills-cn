---
name: voice-call
name_ar: "إجراء مكالمات صوتية"
name_zh: "语音外呼"
description_ar: "ابدأ مكالمات صوتية عبر إضافة voice-call في OpenClaw."
description: Start voice calls via the OpenClaw voice-call plugin.
description_zh: "经 OpenClaw 的 voice-call 插件发起语音通话（Twilio、Telnyx、Plivo 或 mock）并查询通话状态。需要给某人打语音电话时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Call the pharmacy about the prescription"
  - "Check the status of the last call"
examples_zh:
  - "给药店打个电话问处方"
  - "查一下上通电话的状态"
examples_ar:
  - "اتصل بالصيدلية بخصوص الوصفة الطبية"
  - "تحقّق من حالة آخر مكالمة"
author: OpenClaw
version: 1.0.0
tags:
  - voice
  - call
  - development
  - openclaw
license: MIT
---

# Voice Call

Use the voice-call plugin to start or inspect calls (Twilio, Telnyx, Plivo, or mock).

## CLI

```bash
openclaw voicecall call --to "+15555550123" --message "Hello from OpenClaw"
openclaw voicecall status --call-id <id>
```

## Tool

Use `voice_call` for agent-initiated calls.

Actions:

- `initiate_call` (message, to?, mode?)
- `continue_call` (callId, message)
- `speak_to_user` (callId, message)
- `end_call` (callId)
- `get_status` (callId)

Notes:

- Requires the voice-call plugin to be enabled.
- Plugin config lives under `plugins.entries.voice-call.config`.
- Twilio config: `provider: "twilio"` + `twilio.accountSid/authToken` + `fromNumber`.
- Telnyx config: `provider: "telnyx"` + `telnyx.apiKey/connectionId` + `fromNumber`.
- Plivo config: `provider: "plivo"` + `plivo.authId/authToken` + `fromNumber`.
- Dev fallback: `provider: "mock"` (no network).
