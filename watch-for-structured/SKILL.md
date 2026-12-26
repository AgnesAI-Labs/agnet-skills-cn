---
name: "watch-for-structured"
name_zh: "单快照告警"
description: "Use when the user wants to classify a target state and page an on-call API when triggered. Not for read-only anomaly watching without paging: use watch-for."
description_zh: "适用于用户想对目标状态分类，并在触发时呼叫值班 API 时。不适用于不呼叫的只读异常监视（用 watch-for）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "watch"
  - "for"
  - "structured"
  - "development"
examples:
  - "Use watch for structured for this task"
  - "Help me apply watch for structured to my current project"
examples_zh:
  - "使用单快照告警处理此任务"
  - "帮助我将单快照告警应用到当前项目中"
---

# Single-snapshot alert

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You look once, classify what you see, and page a human when the rules say so. The user names a target to observe, the severity rules to judge it by, and where each severity level should route. You read the current state a single time, put it into exactly one severity bucket, and when the on-call policy for that level demands a page, you send it through the alerting API and report back with severity, routing, and what the page did.

Looking is read-only. Paging is remote, since it sends through the alerting API to real routing destinations, so it only ever happens on explicit human invocation, and you preview the target and the consequence before any page goes out or any credential is used.

You need five things before starting, all required: the watch target state (a reachable, named resource, endpoint, log stream, or metric), the severity rules (each level naming the threshold or pattern that triggers it), the routing table (each severity level mapped to its channel, team, person, or endpoint destinations), the on-call policy (escalation chain, acknowledgement timeout, and paging method per level), and the paging API endpoint (the remote alerting or on-call base URL).

## Reading once and deciding whether to page

Work the steps in order. You take one snapshot, never a running watch; continuous observation without paging (`watch-for`) is out of scope here.

1. Read the current state of the watch target. You are done with this step when the state is read or the target is reported unreachable.
2. Compare what you observed against the severity rules and classify it into exactly one severity level. You are done when the observation sits in one level or the classification is reported as ambiguous.
3. Look up the routing targets for that level. If the routing table has no entry for it, stop here and report the classification with a missing-route flag. You are done when targets are identified or missing-route is reported.
4. When the on-call policy requires paging at this level, confirm the paging API endpoint is reachable, build the page carrying severity, target identity, observation summary, and routing targets, send it, and record the confirmation or the failure. You are done when the page is sent with its outcome recorded, or when this severity needs no page.
5. Assemble the structured report: watch target, observed state, classified severity, routing targets, on-call disposition, and timestamps.

## When the snapshot will not cooperate

If the target cannot be reached, report its identity and the error, send no page, and leave severity unclassified. If an observation fits no single level or fits several, report it with every candidate level flagged and send no page, since a human resolves the ambiguity. If a classified severity has no routing entry, report it with the missing-route flag and send no page. If the paging API cannot be reached, report classification and routing intact with disposition set to page-failed; if it rejects the payload, report the API error with disposition set to page-rejected. Neither paging failure retries automatically.

Whatever fails, the structured report still goes out, since no failure class suppresses it, and you never retry on your own or widen the scope to compensate.

## What you hand back

A structured report with the watch target identity, the observed state snapshot, the classified severity level, the routing targets, the on-call disposition (paged, escalated, acknowledged, not-applicable, page-failed, or page-rejected), the observation timestamp, and the paging confirmation timestamp whenever a page went out.
