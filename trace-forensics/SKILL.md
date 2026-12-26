---
name: "trace-forensics"
name_zh: "调用链取证分析"
description: "Use when one failed or slow request must be explained by ordering its spans, logs, and events across services. Not for adding telemetry to services: use observability. Not for diagnosing a live process from debugger or profiler state."
description_zh: "适用于需要按跨服务的 span、日志与事件顺序解释单个失败或慢请求时。不适用于给服务添加遥测（用 observability），也不适用于依据调试器或性能分析器状态诊断线上进程。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: professional
category_name: "Professional Domains"
category_name_zh: "专业领域"
tags:
  - "trace"
  - "forensics"
  - "professional"
examples:
  - "Use trace forensics for this task"
  - "Help me apply trace forensics to my current project"
examples_zh:
  - "使用调用链取证分析处理此任务"
  - "帮助我将调用链取证分析应用到当前项目中"
---

# Trace forensics

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Explain one failed or slow request from its recorded spans, logs, and events across services. The deliverable is a cited timeline with one verified boundary, not a repair. Do not fix unless asked.

## Authority and scope

Work read-only from copies of traces, logs, event records, and configs in the working tree or from explicit artifact paths. Never edit source to repair, never restart or signal services, never change sampling, retention, or alert state, and never delete artifacts or drop data. Before any remote or visible act, such as querying a hosted trace or log backend, inspecting a shared process, or sending a reproducing request, show an exact preview (target, exact query or command, time window, expected side effects, and load cost) and wait for explicit approval in the current turn.

## 1. Bind the request and the window

Record the request identifier and the time window before reading anything else. Identifier means trace ID, request ID, or the exact route plus timestamp plus observed outcome when no ID exists. Window means start and end timestamps with timezone. Also record the expected service path when known.

This step is done when identifier, window with timezone, and expected service path or explicit unknown path are recorded.

## 2. Collect the recorded evidence

Gather the spans, logs, and events inside the window for that identifier. Read local exports with file reads, `rg`, or `jq`; query a hosted backend through its configured CLI or API only after you show the exact preview required in "Authority and scope" and receive explicit approval in the current turn. Keep the exact query or filter, source (backend name or local path), and export path beside each set. Prefer the smallest set that still covers the full path. Mark each service on the expected path (or each discovered service when the expected path is unknown) as covered or as an explicit gap with its source named. Never invent a missing span.

This step is done when every expected service (or every discovered service, noting the expected path is unknown) is marked covered or gap, with query or filter, source, and export path recorded for each set.

## 3. Order entries and correlate IDs

Sort entries by timestamp within each service, then join hops across services on propagated IDs such as trace ID, parent span, request ID, and message metadata. Mark each place where an ID changes, drops, or restarts, and each gap where expected entries are absent. Discard entries outside the window.

This step is done when one ordered timeline links each hop to the next by named IDs, with each ID break and each absence marked.

## 4. Locate the first divergence

Compare the timeline against the expected chronology and name the first place where order, duration, status, or payload departs from it. Record timestamp, involved IDs, expected value, and observed value for that point only. Ignore later effects until this point is fixed in the analysis.

This step is done when the first divergence is named with timestamp, IDs, expected value, and observed value.

## 5. Validate the boundary against code or a fresh trace

Read local source at the claimed boundary (handler, client call, propagation, timeout, retry, or queue hop). Tie the divergence to file, symbol, and line, or to a user-supplied fresh trace export that reproduces it. If capturing a fresh trace requires sending a request (via `curl` or the repository's documented test command), first show the exact preview required in "Authority and scope" and wait for explicit approval in the current turn; if unapproved or unavailable, stop at the code boundary or report it as unverified. When code contradicts the claim, revise the claim instead of keeping it.

This step is done when the claimed boundary carries a file plus symbol plus line or a fresh trace reference, or is reported as unverified with the missing evidence named.

## When to stop instead

- The identifier cannot be bound to one request or the window cannot be bounded: report the candidates tried and stop without editing code.
- IDs do not propagate across a boundary and no join key exists: report the break with its entries and stop as blocked instead of guessing the link.
- Evidence fits two boundaries: report both with their lines and stop as blocked instead of choosing one.
- Permission is denied, the backend is unreachable, or symbols are missing: report the blocker with its remedy and stop.
- A repair is required to proceed: name it without applying it.

## What to hand back

Return the ordered timeline with concrete IDs and timestamps, the first divergence with expected against observed, the validated boundary with file plus symbol plus line or fresh trace reference, the queries with backends and artifact paths, and each gap or unverified point with the missing evidence named. Name the repair owner when known without applying the repair.
