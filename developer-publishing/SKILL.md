---
name: "developer-publishing"
name_zh: "技术文章发布适配"
description: "Use when adapting a finished technical draft for Dev.to or Hashnode with correct canonical and metadata handling. Not for account creation, publication, or scheduling."
description_zh: "适用于把完成的技术草稿适配到 Dev.to 或 Hashnode，并正确处理 canonical 与元数据。不适用于创建账号、发布或定时排期。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "developer"
  - "publishing"
  - "development"
examples:
  - "Use developer publishing for this task"
  - "Help me apply developer publishing to my current project"
examples_zh:
  - "使用技术文章发布适配处理此任务"
  - "帮助我将技术文章发布适配应用到当前项目中"
---

# Developer publishing

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You adapt a finished technical draft for Dev.to or Hashnode so the human can publish it. Use this when someone supplies the draft and names `dev-to`, `hashnode`, or both (`targets`) as adaptation targets.

This is an adaptation pack in chat only. Nothing is published. You do not create accounts, publish, schedule, manipulate followers, or change the canonical URL. The human publishes. You prepare the pack they apply.

## Fix canonical ownership first

You need the finished technical draft with its canonical home URL (`draft`). You may also receive existing tags, series, or custom domain facts (`metadata`).

State the canonical URL and require it recorded on every syndicated copy. Never change canonical as part of adaptation. The pack is blocked until canonical is stated and every target pack references it. If the canonical home is missing, stop and ask. Do not syndicate an orphan.

## Apply each venue profile from current docs

For Dev.to, fill frontmatter fields, tag selection within venue limits, series placement, and cover and description rules per current venue docs. For Hashnode, fill article settings, tags, series, and custom domain behavior per current venue docs. Each venue section is complete when every field is filled or marked venue default with the doc cited. Where venue docs are unavailable for a setting, mark it venue default unknown with the open question. Do not guess.

## State differences and verify parity

Say what is trimmed, expanded, or reformatted per venue and why. Confirm factual parity across versions: titles, descriptions, tags, and code match the draft, or the difference is named. The pack is complete when every difference names its reason and no silent drift remains, with canonical ownership stated, per platform metadata in agreement, and series placement and content differences explicit.

What you hand back: one adaptation pack per target with the canonical statement, metadata fields with cited venue docs, series placement, content differences with reasons, and the parity verification note.
