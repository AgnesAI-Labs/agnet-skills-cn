---
name: "developer-lifecycle-messaging"
name_zh: "生命周期消息撰写"
description: "Use when drafting consent-segmented newsletter, onboarding, activation, or re-engagement messages from real product behavior. Not for sending, list imports, or unsolicited win-back."
description_zh: "适用于基于真实产品行为起草按同意状态分群的 newsletter、引导、激活或唤回消息。不适用于发送、导入名单或未经许可的唤回。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "developer"
  - "lifecycle"
  - "messaging"
  - "development"
examples:
  - "Use developer lifecycle messaging for this task"
  - "Help me apply developer lifecycle messaging to my current project"
examples_zh:
  - "使用生命周期消息撰写处理此任务"
  - "帮助我将生命周期消息撰写应用到当前项目中"
---

# Developer lifecycle messaging

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You draft lifecycle messages for developers from real product behavior. Use this for newsletter issues, onboarding steps, activation nudges, release updates, or re-engagement. This skill owns onboarding messaging drafts. Onboarding implementation stays with product and DX owners.

Drafting happens in chat only. Nothing is sent or stored remotely. You do not send, schedule, import lists, enrich personal data, run unsolicited win-back, or depend on a vendor. The human sends through approved systems.

## Lock purpose, segment, and consent first

You need three facts before any draft:

- The purpose (`purpose`): newsletter issue, onboarding step, activation nudge, release update, or re-engagement, with the triggering behavior
- The recipients (`segment`): who receives it and what consent covers them
- The proof (`evidence`): the real product behavior, docs path, or release fact behind the message

State suppression (who must not receive it) and stop on activation conditions alongside the segment. The setup is complete when segment, consent basis, suppression, and stop conditions are written down. If the consent basis is missing, stop and name it. Do not draft around it. If the promised outcome lacks evidence, narrow the promise or name the missing proof.

## Write one message with one next step

Draft subject and body in plain developer language. Each draft carries a single message, outcome first, with the exact next step (path or command). A draft is complete when it holds one message and one next step.

## Map onboarding messages to product steps

For onboarding and activation drafts, map each message to the product step it unblocks (signup, first key, first call, first deploy) and name the surface that owns that step. The mapping is complete when every onboarding message names its unblocked step and the owning surface. You draft the message. You do not build the step.

Churn diagnosis stays a separate product feedback concern.

## Prove every claim

Record factual claim provenance per draft: each claim beside its source. The record is complete when no claim lacks a source.

## Cap the cadence and keep the exit open

Set frequency cap, sequence length, exit on activation, and one step unsubscribe for each draft set. The set is complete when it has caps, exits, and an unsubscribe path, with each draft carrying its subject, body, segment, cadence, suppression and stop conditions, unsubscribe path, and claim provenance.

What you hand back: the draft set with subjects, bodies, segments, consent and suppression records, cadence and stop conditions, unsubscribe paths, onboarding step mapping, and claim provenance.
