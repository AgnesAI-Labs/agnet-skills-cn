---
name: cowork-qbr-builder
name_ar: "منشئ مراجعة الأعمال الربع سنوية"
description: >-
  Build a quarterly business review from a client folder -- reports, usage
  exports, support tickets, meeting notes, emails. Extracts delivered value with
  receipts, surfaces risks before the client does, and drafts the QBR narrative
  plus expansion asks. For agencies, consultancies, and CS teams.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - cowork
  - qbr
  - builder
examples:
  - Use cowork qbr builder for this task
  - Help me apply cowork qbr builder to my current project
name_zh: "客户季度业务复盘"
description_ar: "ابنِ مراجعة أعمال ربع سنوية من مجلد عميل — تقارير، وتصديرات استخدام، وتذاكر دعم، وملاحظات اجتماعات، ورسائل بريد. يستخرج القيمة المُسلَّمة بالإيصالات، ويكشف المخاطر قبل العميل، ويصوغ سرد QBR وطلبات التوسع. للوكالات والمستشارين وفرق CS."
description_zh: >-
  根据客户文件夹中的报告、用量导出、工单、会议纪要和邮件，构建季度业务复盘 QBR：用具体交付物证明已创造的价值，提前暴露风险，并起草 QBR 叙述和增购提案。
examples_zh:
  - "根据这个季度的客户报告和工单，帮我写一份 QBR 的叙述内容和增购建议"
  - "整理这个客户本季度的交付成果和用量数据，找出需要提前沟通的风险"
examples_ar:
  - "استخدم منشئ مراجعة الأعمال الربع سنوية لهذه المهمة"
  - "ساعدني في تطبيق منشئ مراجعة الأعمال الربع سنوية على مشروعي الحالي"
---

# Cowork QBR Builder

Prepare a QBR the way a top customer-success lead does: prove the value delivered with specifics, name the problems before the client names them, and earn the expansion conversation. Input: a folder of client artifacts for the quarter -- status reports, deliverables, usage/analytics exports, support tickets, meeting notes, email threads -- plus the engagement's stated goals if documented.

## Workflow

1. **Reconstruct the quarter.** From the folder, build a timeline of what actually happened: deliverables shipped (with dates), meetings held, issues raised and resolved, scope changes. Distinguish documented fact from inference.
2. **Score against goals.** Map the quarter's work to the engagement's stated objectives. For each goal: status (achieved/on-track/at-risk/missed), the evidence, and the metric where one exists. If no goals were ever documented, say so -- and propose measurable ones for next quarter, because that gap is itself a finding.
3. **Mine the wins.** Extract concrete value receipts: metrics that moved, hours saved, incidents prevented, quotes from the client's own emails ("this saved our launch"). Specific and cited beats impressive and vague.
4. **Face the misses.** List what slipped, stalled, or disappointed -- with the honest reason and the fix already in motion. A QBR that hides the miss the client remembers loses the room.
5. **Health and risk read.** From ticket sentiment, email response patterns, meeting attendance, and champion activity: engagement health (strong/stable/drifting), risks (champion departure, budget noise, declining usage), and renewal posture.
6. **Draft the QBR.** Output `qbr-[client]-[quarter].md` structured for a deck: executive summary, goals scorecard, wins with receipts, misses with fixes, next-quarter plan, and -- only where the evidence supports it -- 1-2 expansion recommendations framed around the client's goals, not your revenue. Hand to `pptx` or `presentation-design-enhancer` for the deck build.

## Rules

- Every win cites its source artifact. Unsupported claims get cut, not softened.
- Report the quarter that happened, not the quarter that was planned. If the folder shows drift, the QBR shows drift.
- Client's language over your jargon: pull their vocabulary from their own emails and notes.
- Expansion asks must trace to an observed need in the artifacts. No need observed, no ask drafted.
- Keep confidential internal material out: internal cost notes, margin discussions, and team-performance comments in the folder never surface in client-facing output.
- If the folder is thin (< 5 substantive artifacts), lead with the documentation gap and build what is defensible rather than padding.

## Quick Commands

- "Build the QBR from [folder]" -- full workflow
- "Just the wins" -- step 3, receipts list
- "Health check" -- step 5 only
- "What should next quarter's goals be?" -- proposed measurable objectives from the evidence
