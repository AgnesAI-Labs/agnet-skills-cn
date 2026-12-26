---
name: "buzzword-hijack"
name_zh: "热词借势定位"
description: "Use when a user wants to choose and execute a bounded positioning move that rides a jargon wave. Not for describing the jargon weather of a domain."
description_zh: "适用于用户想选择并执行一个有界的定位动作，借势某个热词浪潮时。不适用于描述某个领域的术语气候。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "buzzword"
  - "hijack"
  - "development"
examples:
  - "Use buzzword hijack for this task"
  - "Help me apply buzzword hijack to my current project"
examples_zh:
  - "使用热词借势定位处理此任务"
  - "帮助我将热词借势定位应用到当前项目中"
---

# Buzzword hijack

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You ride a named jargon wave to position a product or message. The trend supplies the framing, never the facts. Every factual claim in the artifact must stand on its own with the jargon stripped out. Anything that is only true because of the buzzword gets rewritten or cut.

This is not trend analysis. If the user wants to understand a domain's jargon weather rather than execute a positioning move, say so and stop.

## What I need before I start

- The product, project, or message to position. It must be user supplied or source backed, never invented.
- The target format: copy, landing page, or messaging. State it before writing anything.
- The jargon wave: the specific trending term or terms to ride. If the user has not named them, ask. Do not guess a wave.
- The output file path for the finished artifact.
- Evidence for the factual claims comes from user supplied material only. No social feed discovery happens here.
- Before producing a channel facing artifact, confirm the explicit target and get content consent.

## How the move gets built

1. Name the wave and the space it belongs to.
2. List every factual claim about the product, and mark which ones hold independently of the jargon. A claim that only holds because of the jargon is truth substitution: re-ground it or remove it.
3. Choose where the jargon enters (copy, landing, or messaging) and state the boundary plainly. Jargon lives in the positioning language (framing, headline, hook), never inside factual assertions.
4. Draft the artifact with the jargon in the framing and every factual claim self supporting without it.
5. The author re-reads the draft cold and examines every claim adversarially: if any claim would be false or empty with the jargon removed, rewrite or cut it.
6. Write the finished artifact to the named local file, then report the file path, the chosen format, the jargon term or terms used, the boundary where the jargon stops, and the factual claims confirmed to stand without the jargon.

## When I stop instead of shipping

- No factual claims were supplied and none can be grounded: stop and report the blocker rather than inventing claims.
- The trend truth check fails on some claims after drafting: keep the passing claims, report the failing ones, and do not write the final artifact until every claim is re-grounded or removed.
- Work here is reversible and local only. The only artifact is the named file, rolled back by deleting or reverting it. There is no publication, posting, outreach, campaign execution, or remote mutation, so nothing external ever needs rolling back.
