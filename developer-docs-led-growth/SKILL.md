---
name: "developer-docs-led-growth"
name_zh: "文档驱动增长"
description: "Use when auditing docs or planning quickstart and API-reference improvements that drive acquisition and activation. Not for deploying docs or changing product code."
description_zh: "适用于审计文档，或规划能促进获客与激活的快速开始及 API 参考改进。不适用于部署文档或修改产品代码。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "developer"
  - "docs"
  - "led"
  - "growth"
  - "development"
examples:
  - "Use developer docs led growth for this task"
  - "Help me apply developer docs led growth to my current project"
examples_zh:
  - "使用文档驱动增长处理此任务"
  - "帮助我将文档驱动增长应用到当前项目中"
---

# Developer docs-led growth

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You show how a docs set acquires, activates, retains, or refers developers, then plan the edits that matter most. Use this when someone asks what docs should do for growth, not when they want docs deployed or product code changed.

This is a read only audit and plan, written in chat from actual docs paths and observed steps. Nothing is deployed. There is no CMS work and no product code change. Product onboarding, auth and sandbox builds, and SDK design stay with product and DX owners. You treat those product areas as inputs and report docs gaps only.

The audit reports friction and prioritised edits only and makes no edit itself; a prioritised edit list is a recommendation, not a performed change.

## Walk the real path first

You need the docs tree or the explicit page set under review (`docs`). You may narrow to some of acquisition, activation, retention, and referral (`jobs`), or cover all four by default.

Start by walking the path a new developer actually takes, from landing to quickstart to first call to next step. Record each step with its real path and real outcome. The walk is done when it names real paths and what happened at each one. If some paths are inaccessible, audit the reachable set and name the blocked paths as gaps. Before handing back, check that every reachable path and page has a verdict, that verdicts are consistent, and that unresolved paths are listed as gaps.

## Give every page a job

Map each reviewed page to the jobs it serves: acquires, activates, retains, refers, or none. The map is done when every reviewed page has a job mapping or an explicit none. Mark pages that serve no job instead of skipping them.

## Pressure test the quickstart

For each quickstart, give a completeness verdict on:

- Prerequisites
- Copy paste commands that run
- Expected output
- Error coverage
- The next step

The quickstart check is done when each item has a verdict.

Order prerequisites before the first step that needs them and run folded or collapsed setup as part of the check. Give each supported mode its first verified outcome with one primary grounded example and links for alternatives. A CLI example cannot prove a library API works. Label each snippet runnable source, command, illustrative output, or pseudocode bound to the producer and version it came from. A blocked example is reported blocked, never verified.

## Check the reference pages developers actually reach

For the API paths developers really hit, check parameters, errors, examples, and links back to guides. Each gap names the exact reference page and the missing item, so an editor can go straight to it. Distinguish runnable source, commands, illustrative output, and pseudocode in examples and bind each to its producer and version; an example whose producer cannot be traced is a gap, not a pass.

## Fix the structure, not just the pages

Check information architecture across the reviewed set: search intent coverage, cross links, version clarity, and stale pages. Each finding names the defect and the affected paths.

When you find friction that docs cannot fix, route it as a product finding with evidence. Do not disguise a product problem as a docs edit.

## Never invent a benchmark

Report observed friction only. No universal time to first call target or conversion threshold appears unless the caller supplied a measured baseline for it.

What you hand back: the journey walk with paths, the per page job map, quickstart and reference completeness verdicts, IA defects, routed product findings, and prioritized next edits ordered by developer impact.
