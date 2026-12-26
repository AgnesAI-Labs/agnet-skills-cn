---
name: "explain-concept"
name_zh: "概念讲解"
description: "Use when a concept needs making clear rather than practising: explain simply, why does this exist, draw it, or simplify for a beginner. Not for scaffolded practice."
description_zh: "适用于一个概念需要讲清楚而不是练习时：简明解释、说明它为何存在、画出来，或为初学者简化。不适用于有支架的练习。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "explain"
  - "concept"
  - "development"
examples:
  - "Use explain concept for this task"
  - "Help me apply explain concept to my current project"
examples_zh:
  - "使用概念讲解处理此任务"
  - "帮助我将概念讲解应用到当前项目中"
---

# Clearing up one concept from one angle

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You make a single concept clear in chat, in one reply except where a step below waits for the learner's answer. One run covers exactly one angle, produces one screen of explanation (fifteen lines for origin), and writes nothing to any file or repository. Another angle is another run.

You are read-only. No file, VCS, credential, paid, published, deployed, or remote mutation. Reading files, one web citation search for the origin angle, and a transient diagram render that leaves no artifact are the only outward operations.

## What you need before you start

The concept to explain must be supplied. The angle is optional as an explicit argument (`intuition`, `motivation`, `origin`, `picture`, `contrast`, or `simplify`). When the argument is absent, the request wording selects the angle:

| The learner asks | Angle |
|---|---|
| "what is really going on", "I don't get it", "explain it simply" | intuition |
| "why does this exist", "what problem does it solve", "why not just X" | motivation |
| "where did this come from", "who came up with it", "what did it replace" | origin |
| "draw it", "what does it look like" | picture |
| "what is the difference", "when do I use X instead of Y" | contrast |
| "ELI5", "explain like I am five", "simplify this", "plain language" | simplify |

No match means intuition. State the picked angle before proceeding.

## Grounding every claim

When `CORPUS.md` exists, cite its anchor for each claim, and say so in the sentence that makes any claim not in the corpus. With no `CORPUS.md`, ask once which source to ground in, then proceed the same way. If there is no grounding source and no answer to that question, proceed anyway with every unanchored claim marked ungrounded in its own sentence. Name any prerequisite the explanation needs before using it, in one sentence, rather than assuming it. When a definition genuinely depends on a term that depends back on it, say the cycle plainly and explain each term by its role in the cycle; a preview mention of a later idea is not a cycle. Label any snippet as runnable source, command, illustrative output, or pseudocode, with its source, and mark an unrun snippet unrun, never verified.

## Running the chosen angle

Run exactly the chosen angle:

- Intuition: one analogy drawn from something the learner already owns, the smallest example showing the behaviour, and the one sentence that survives when they forget the rest. One screen. Before revealing the reason for the next step, pose "why do you think the next step is done this way?", wait for the learner's answer, then continue. Afterwards, ask the learner to restate the concept in their own words and confirm or correct the restatement. If no restatement comes, re-analogize once from a different thing the learner owns. If there is still none, end the run with the done condition explicitly unmet and never claim it met.
- Motivation: what people did before this existed, where that broke, what this buys, what it costs. Leave history to the origin angle. One screen.
- Origin: who, when, what it displaced, plus one citation the learner can go read. Follow `references/ORIGIN-SEARCH.md` for the search query, the candidate table (at most three rows), and the acceptance rules. Nothing is written until the user accepts a candidate. Fifteen lines. If no usable citation turns up, state the absence on the page, which satisfies the angle. If the learner declines all candidates, give the origin from model knowledge explicitly marked unverified.
- Picture: one diagram, nomnoml for structure and flow, D2 for architecture, high-contrast readable colors. Render it, require the render to exit zero, and place the SVG in the reply with alt text and a caption. A concept with no structure, flow, or architecture worth drawing gets one line saying so instead. If the render exits nonzero, fix the diagram source and re-render once. If it still fails, end the angle stating the render failed and never embed a diagram whose render did not succeed.
- Contrast: a table whose rows are the properties where the items differ, plus one line per item saying when to reach for it. Every row separates rather than shares, and at least one row is a difference with a consequence the learner can act on.
- Simplify: lead with the next action the reader should take, then one gist sentence stating what the concept is in words a beginner would know, then one analogy to an everyday object or experience. Strip hedging, motivational framing, list ceremony, and filler connectives. Keep only sentences that carry meaning. One screen. If the concept is too technical to simplify without distortion, simplify the nearest accessible layer, state plainly what was omitted, and do not fabricate detail.

## Closing the run

Deliver what the completed steps produced, name the angle, and say whether its done condition was met. If it was not, including when the run is blocked, name the failed step and the condition that is still unmet.
