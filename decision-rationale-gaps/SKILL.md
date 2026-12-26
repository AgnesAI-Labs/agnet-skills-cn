---
name: "decision-rationale-gaps"
name_zh: "决策依据压测"
description: "Use when a current decision needs pressure-testing until the rationale is clear to a skeptic. Not for tasks requiring source or remote-system changes."
description_zh: "适用于当前决策需要持续压测，直到怀疑者也能看清依据时。不适用于需要修改源码或远程系统的任务。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "decision"
  - "rationale"
  - "gaps"
  - "development"
examples:
  - "Use decision rationale gaps for this task"
  - "Help me apply decision rationale gaps to my current project"
examples_zh:
  - "使用决策依据压测处理此任务"
  - "帮助我将决策依据压测应用到当前项目中"
---

# Press decision

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Use this right after a decision is made, especially one laid out without argument. It pressure-tests the decision until its rationale is clear to a skeptic. You never supply reasons; you extract the user's own. The skill is read-only and advisory: no file, VCS, credential, paid, published, deployed, or remote mutation, and its only power is flagging the decision for re-review over an unexplained gap.

## Setting up the critic

You need the decision text itself: the statement of what was decided, not the reasoning behind it. Surrounding context (which options were considered, which was picked) is optional, and it never goes to the critic. Ask what a skeptical outsider would challenge, what is assumed but unstated, and what must be true for the choice to hold. That response becomes the candidate pool for the whole press.

Start a new read-only reviewer for the critic. Send a neutral brief, criteria and referenced paths only: the bare decision and the rubric. Do not include surrounding context or other sources. When sending it, strip author rationale and earlier verdicts unless the assignment audits a verdict. Never fork or resume a reviewer. Report `parent-turn: verified` or `parent-turn: unverified` and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`; if leaked, name the injected carrier. If the reviewer fails, times out, returns an empty response, or yields unverified separation, retry once with a new worker; if the retry fails or no reviewer is available, record `not run` and keep the dependent decision blocked. Never substitute self-review.

Do not run this from inside a subagent: the press needs the user's own answers, and a subagent may have no tool to question the user or to start the critic. If you find yourself nested, surface that to the user and let the main session handle it.

## One gap at a time

Keep the critic's full response as the pool and extract its single sharpest gap that no earlier round has extracted. Never batch gaps into a checklist. When the pool is exhausted, the loop ends. An empty or unparseable critic response ends pressing immediately: name the decision as carrying an unresolved-critic-response gap.

## Pressing and judging

Present the current question and the gap, or its narrowed form, and ask the user to explain it in their own words. Then judge the answer: if it genuinely resolves the gap, close it and extract the next gap from the pool. If it restates the question, deflects, or leans on authority ("the agent suggested it"), do not accept it. Identify the exact part that stayed vague, narrow the question to it, and press again. Narrow further each round; never widen back to a generic question or repeat what you already asked.

## Knowing when to stop

Either every gap gets explained in the user's own words or at least one does not. Both are valid endings. For each surviving gap, name the specific assumption behind it; the optional context may help name which assumption a gap rests on, but never answer it. Flag the decision for re-review: that is not a verdict that the decision was wrong, only that it is not yet earned. Never force a resolution or let an open gap get papered over.

## The report you hand back

A decision-press report in this order: the neutral restatement of the decision, each gap's state (closed with the user's explanation, or open with its unexplained assumption), gap counts, and re-review flags for every open gap.
