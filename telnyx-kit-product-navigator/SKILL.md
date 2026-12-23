---
name: "telnyx-kit-product-navigator"
name_ar: "دليل منتجات Telnyx"
description: >-
  Pick the right Telnyx product and API for a job before writing code. Use at the START of any Telnyx build: maps use cases (notifications, 2FA, voice agents, contact centers, email, IoT, video, fax, Twilio migration) to the correct product, API surface, and companion skill. Do not use for a fixed-design compliance review, a runtime incident diagnosis, or a task where the Telnyx product has already been selected.
author: "telnyx"
version: "1.0.0"
license: MIT
category: development
category_name: Developer Tools
category_name_zh: 开发工具
category_name_ar: "أدوات المطوّرين"
tags:
  - telnyx
  - kit
  - product
  - navigator
examples:
  - Use telnyx kit product navigator for this task
  - Help me apply telnyx kit product navigator to my current project
name_zh: "Telnyx 产品选型导航"
description_ar: "اختر منتج Telnyx وواجهة API الصحيحين لمهمة قبل كتابة الشيفرة. استخدمه في بداية أي بناء Telnyx: يربط حالات الاستخدام (الإشعارات، و2FA، ووكلاء الصوت، ومراكز الاتصال، والبريد الإلكتروني، وIoT، والفيديو، والفاكس، والترحيل من Twilio) بالمنتج الصحيح وسطح API والمهارة المرافقة. لا تستخدمه لمراجعة امتثال تصميم ثابت، أو تشخيص حادث تشغيل، أو مهمة اختير فيها منتج Telnyx مسبقًا."
description_zh: "在写代码前按场景挑选合适的 Telnyx 产品和 API：把通知、2FA、语音智能体、联络中心、邮件、IoT、视频、传真、Twilio 迁移等需求映射到对应产品、API 接口和配套技能。"
examples_zh:
  - "我想做短信验证码和语音验证码登录，Telnyx 该用哪个产品"
  - "从 Twilio 迁到 Telnyx 做联络中心，应该选哪些产品和 API"
examples_ar:
  - "استخدم دليل منتجات Telnyx لهذه المهمة"
  - "ساعدني في تطبيق دليل منتجات Telnyx على مشروعي الحالي"
---

# Telnyx Product Navigator

Answer three questions, then jump to the row that matches.

## Continue in your client

- **Codex or Claude with the Telnyx Developer Kit installed**: Use the
  installed OAuth-authenticated `telnyx-developer-kit` MCP connector
  (1.0.0-preview.8). Call `list_api_endpoints` to search the public Telnyx API
  documentation, then call `get_api_endpoint_schema` for that endpoint before
  writing a request. The catalog covers the public Telnyx API. The two catalog
  tools only read documentation; they cannot call the endpoints.
  After sign-in, the connector also has account tools: reads (calls,
  recordings, assistants, conversations, insights, numbers, apps, messaging
  settings, balance, models, voices) and writes (manage AI assistants and
  their tests, route numbers, set insight templates, index knowledge bases,
  assign messaging profiles, send one SMS or MMS, place and end AI calls).
  Every write needs the user's explicit yes first (`telnyx-kit-guardrails`).
  Number Lookup is not available through this connector, even with approval;
  there is no catch-all executor or MCP App. Do not ask for or accept a
  Telnyx API key in chat.
- **Claude with only a product plugin installed**: Use matching
  `telnyx-<product>-*` skills from that installation. Product plugins do not
  imply that the separate Developer Kit MCP is installed. If a needed skill is
  absent, name the companion plugin and ask before installing it; never issue
  a `/plugin install` command automatically.
- **Cursor**: Matching canonical product skills are already bundled in the
  flat Telnyx Cursor plugin. Load the relevant `telnyx-<product>-*` skill or
  skills from the current installation; do not run Claude `/plugin install`
  commands.

## Use case → product

| You want to… | Product | API surface | Optional reference pack |
|---|---|---|---|
| Send SMS/MMS notifications or alerts | Messaging | `POST /v2/messages` | telnyx-messaging plugin |
| Verify users by OTP (SMS, call, flash call) | Verify | `POST /v2/verifications/{sms\|call\|flashcall}` | telnyx-verify plugin |
| Send WhatsApp messages | WhatsApp Business | WhatsApp API | telnyx-whatsapp plugin |
| Send or receive email | Email | `/v2/email_messages` + inbox/domain APIs | telnyx-email plugin |
| Serve voice menus / IVR from XML | TeXML | TeXML Application + XML docs | telnyx-platform plugin |
| Drive calls imperatively from code (AI agents, dynamic flows) | Call Control | `POST /v2/calls` + per-call actions | telnyx-voice plugin |
| Build a browser/mobile softphone | WebRTC SDKs | Credential connections + SDKs | telnyx-webrtc plugin |
| Real-time media into your AI model | Media Streaming | `<Connect><Stream>` or Call Control streaming | telnyx-voice plugin |
| Speech-to-text / text-to-speech | STT / TTS | OpenAI-compatible + TTS API | telnyx-stt / telnyx-tts plugins |
| Buy, configure, port numbers | Numbers | `/v2/available_phone_numbers`, `/v2/number_orders`, porting | telnyx-numbers plugin |
| Look up carrier/caller data for a number | Number Lookup | `GET /v2/number_lookup/{number}` | Separate API integration with explicit billable-operation approval; unavailable in the hosted connector |
| Send/receive fax | Programmable Fax | Send: `POST /v2/faxes` with `connection_id`; receive: create with `POST /v2/fax_applications`, then assign the number using `PATCH /v2/phone_numbers/{id}` with the Fax Application ID as `connection_id` | telnyx-platform plugin |
| Connect a PBX/SIP system | SIP Trunking | credential or IP connections | telnyx-platform plugin |
| Cellular connectivity for devices | IoT SIM | `/v2/sim_cards` (eSIM buys use `amount`) | telnyx-platform plugin |
| Video rooms | Video | `/v2/rooms` + top-level room resources | telnyx-webrtc plugin |
| Move an existing Twilio app | Migration | — | telnyx-twilio-migration skill (in telnyx-platform) |

## Decision rules the tables cannot express

- **TeXML vs Call Control**: TeXML when your logic fits declarative XML
  responses to webhooks (classic IVR, Twilio-style apps — and the direct
  TwiML migration target). Call Control when code must decide mid-call
  (AI agents, complex routing): every action is a REST command against
  `call_control_id`, no XML round-trip.
- **US A2P sender registration is sender-specific**: local 10-digit long
  codes use a 10DLC brand and campaign linked to the sending number's
  messaging profile; toll-free senders use toll-free verification; short
  codes use carrier approval/provisioning. Consent and opt-out handling,
  including STOP, apply to every sender type (see telnyx-kit-guardrails).
- **A message needs a messaging profile via the sending number's assignment
  or an explicit `messaging_profile_id`** — per-request passing is an
  override, not a requirement.
- **Voice AI stack shortcut**: inbound number → TeXML `<Connect><Stream>` or
  Call Control streaming → your model → TTS back. Do not build a webhook
  server just to answer calls if `<Connect>` to an AI Assistant fits.
- **Any voice flow that records or transcribes**: route through
  telnyx-kit-guardrails before implementation so recording starts only after
  applicable notice/consent and the retention, access, deletion, and failover
  policy is explicit.
- **Coming from Twilio**: product names map non-obviously (Messaging Service
  → messaging profile, TwiML App → TeXML Application, Verify Service →
  Verify profile). Messaging, TeXML, Verify and Numbers require separate API documentation
  or matching installed product skills. The connector's catalog can find their
  public endpoints, but never infer that a missing search result means the
  product is unsupported by Telnyx. In any client, use `telnyx-twilio-migration` only when it is already
  installed or the user explicitly chooses its companion package. Treat any
  separate migration package as an explicit user choice, not an automatic
  dependency.

## Anti-patterns

- Hand-rolling OTP flows on raw SMS when Verify exists.
- Polling call state when webhooks/streaming deliver events.
- Buying numbers without checking `cost_information.monthly_cost` first.
- Treating fax/video/IoT as unsupported: they are first-class APIs.
