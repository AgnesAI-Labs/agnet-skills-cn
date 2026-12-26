---
name: "offer-page-brief"
name_zh: "产品方案页简报"
description: "Use when designing an evidence-led offer, alternative, or comparison page brief from confirmed facts before writing final copy. Not for false claims, implied endorsement, or implementing or publishing the page."
description_zh: "适用于在写最终文案前，基于已确认事实设计有证据支撑的方案、替代方案或对比页简报。不适用于虚假宣称、暗示性背书，或实现/发布页面。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "offer"
  - "page"
  - "brief"
  - "development"
examples:
  - "Use offer page brief for this task"
  - "Help me apply offer page brief to my current project"
examples_zh:
  - "使用产品方案页简报处理此任务"
  - "帮助我将产品方案页简报应用到当前项目中"
---

# Offer page brief

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Design an evidence-led offer, alternative, or comparison page brief from confirmed facts before final copy is written. You map the offer or comparison completely, formulate one proposition only from what the proof supports, give competitors honest sourced credit, flag legally sensitive passages for human review, and hand over a blueprint a writer or designer can build from. Nothing here invents, builds, or publishes.

This skill is read-only. It produces a blueprint and production requirements in chat for the user or a requested writing or design handoff. It never implements the page, never publishes it, and never delivers final copy. There are no trademark-domain tactics, no keyword bidding, and no unlicensed logo or endorsement implication.

## What you need

- `offer` (required): category, deliverable, features and mechanisms, price and terms (or `subject`: the product and named alternatives being compared).
- `audience` (required): one primary audience in one situation. Multiple audiences mean separate briefs.
- `action` (required): the one principal action the page asks for. Multiple actions mean separate briefs.
- `proof` (required): supplied evidence, product and competitor docs, cited observations with dates, available visuals, eligibility and fit limits, and optional migration paths.

## Map the offer, then proposition it

Build the offer map with all ten slots filled or explicitly marked missing: category and deliverable; audience and situation; features and mechanisms; supported consequences; proof; price and terms; eligibility and fit limits; approved comparisons; available visuals; missing support. From the supported consequences alone, formulate one internal proposition containing no claim missing from the proof slot.

## Shape the page and comparison blocks

Select only page blocks that answer distinct buying questions (fit, mechanism, proof, terms, risk, next step) and drop decorative blocks, so each block names the buying question it answers. Every visual instruction must state what evidence it shows, never decoration: each visual carries an evidence caption requirement. State transaction terms and the actual next step in plain terms, including price, terms, eligibility, limits, and exclusions.

When building an alternative or comparison section:

- Use nuanced states (`full`, `partial`, `beta`, `not available`, `unknown`) instead of binary checkmarks, citing a source on every cell.
- State each compared alternative's strengths honestly alongside its gaps, with a source for each strength.
- Include migration guidance covering path, effort, limits (`unknown` when unknown), and rollback.
- Stamp the update date and attach a recheck trigger to every volatile claim.

## Verify claims and legal boundaries

Confirm no testimonial, result, urgency, scarcity, guarantee, price, or competitor claim is invented: every persuasion element traces to proof or is dropped or marked unknown. Truthful urgency (real deadlines, real capacity) may appear only with proof attached. When offer facts or proof are missing, produce the blueprint skeleton with missing support flagged as production blockers.

Flag legal review triggers (trademarks, trademark-domain tactics, keyword bidding, unlicensed logos, endorsement language, performance claims, dependence on missing upstream pages), naming the exact passage and the question for review. Stop any flagged passage until human legal review clears it.

## What you hand back

A page blueprint in chat: the offer map, the internal proposition, the ordered page path with per-block buying questions, sourced comparison table and migration guidance when comparing alternatives, visual evidence requirements, terms and call-to-action specification, update date and recheck triggers, legal review flags, missing-support blockers, and the verification record. Include a requested writing or design handoff in the response without another confirmation. Do not send it to an external recipient.
