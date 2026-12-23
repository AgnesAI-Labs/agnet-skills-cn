---
name: facetime
name_ar: "اتصال FaceTime"
name_zh: "FaceTime 通话"
description_ar: "افحص المراحل الداخلية لـ FaceTime، وابدأ مكالمة معتمدة إلى معرف مالك مُهيأ، واطلب إنهاء المكالمة عبر facetime_call."
description: Inspect FaceTime internal stages, place an approved call to a configured owner handle, and request hangup through facetime_call.
description_zh: "检查 FaceTime 内部阶段、向配置的机主号码发起已批准的通话，并通过 facetime_call 请求挂断；只用 facetime_call，只读检查用 get_status。需要发起 FaceTime 通话时使用。"
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
examples:
  - "Call my partner on FaceTime"
  - "Check if FaceTime is ready"
examples_zh:
  - "用 FaceTime 给我对象打个电话"
  - "检查一下 FaceTime 是否就绪"
examples_ar:
  - "اتصل بشريكي عبر FaceTime"
  - "تحقق مما إذا كان FaceTime جاهزاً"
author: OpenClaw
version: 1.0.0
tags:
  - facetime
  - development
  - openclaw
license: MIT
---

# FaceTime

Use only `facetime_call`. Do not use shell commands or another call tool.

- Use `get_status` or `check_readiness` for read-only inspection. Report the
  returned fields as internal stages. Never infer that a remote participant
  answered, heard audio, or can hear audio from readiness flags.
- Use `initiate_call` only for the exact owner handle the user requested.
  Default to `audio`; use `video` only on an explicit request. OpenClaw obtains
  one-shot approval before dialing.
- Report only the returned `pending` or `ringing` state. Do not invent a later
  carrier state.
- Use `end_call` to request hangup. A successful tool result means the request
  entered the carrier lifecycle; report stronger closure only when a later
  status result contains no active or pending call.
- If a call or dial is already present, do not start another.
- Never install/update/uninstall the driver, change SIP or developer-tools
  policy, grant permissions, edit `allowedCallers`, or operate System Settings.
  Those are explicit operator-admin actions.
