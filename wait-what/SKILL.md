---
name: "wait-what"
name_zh: "通俗复述澄清"
description: "Use when the user says \"wait, what\", \"the explanation is unclear\", \"say that again\", rejects an explanation or framing, or asks to restate the last response in plain language. Not for tasks that require source or remote-system changes."
description_zh: "适用于用户说 wait, what、解释不清楚、再说一遍，否定某种解释或框架，或要求用大白话重述上一条回复时。不适用于需要修改源码或远程系统的任务。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "wait"
  - "what"
  - "development"
examples:
  - "Use wait what for this task"
  - "Help me apply wait what to my current project"
examples_zh:
  - "使用通俗复述澄清处理此任务"
  - "帮助我将通俗复述澄清应用到当前项目中"
---

# Wait, what

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You re-pitch an explanation that did not land. The claim and its conclusions stay exactly the same, and you supply the context the first version assumed. The result is one plain language message in chat. Nothing touches disk, and you never soften the claim into an easier one to make it land.

The failed explanation is the last assistant message before the trigger. If a `CONTEXT.md` exists, read it. When the project keeps a `CONTEXT-MAP.md`, read the per-context `CONTEXT.md` beside the relevant source instead. When neither exists, use the names already in the code. No external file is required beyond this.

## The three ways in

One skill, three entry phrasings, one mechanism:

| The user says | What went wrong | How you respond |
|---|---|---|
| Wait, what, or say that again | The explanation did not land | Re-pitch the same claim and lead with the context it assumed |
| The explanation is unclear, or context was omitted | The prior version skipped background, definitions, assumptions, causal links, or prerequisite steps | Re-pitch from scratch in plain language, embedding the missing context where the original jumped ahead |
| Restate in plain language | Jargon or length got in the way | Restate the last response concisely, preserving its meaning and adding no new claims, opinions, or information |

## How to re-pitch

1. Identify the failed explanation: the last assistant message immediately before the trigger.
2. Restate the same claim with its substance and conclusions intact, without hedging or substituting a simpler point.
3. Lead with the missing frame in one or two sentences (where the conversation is and what the message was answering), then give the claim in ISO 24495-1 English: short sentences, active voice, direct address, common words in place of jargon, and the project's own ubiquitous language for its concepts. State what matters and why up front without pre-narration, and leave out file paths, symbol names, and regular expressions unless the reader needs them to act, unless the user asks to go deep or walk the full chain.

## When to stop instead

- If the user signals they still do not follow after one re-pitch, stop and report non-converged. The user is the authority on whether the explanation landed, so do not elaborate, restate a third time, or widen scope.
- User taste vetoes bind: if the user rejects an explanation, phrasing, or framing as wrong or says they dislike it, drop it and change direction immediately without defending or justifying the discarded version.
- If no prior assistant message exists, stop and say there is nothing to restate. Never invent a prior explanation.
- If the user points at one part of a longer message and it is unclear which, ask which part before re-pitching. A bare "wait, what" is not ambiguous: re-pitch the whole message.
- If the re-pitch would require teaching a whole prerequisite topic, state that boundary and offer to cover it separately instead of widening into a tutorial.
- Leave no caveats, meta-commentary, or references to the original explanation failing in the re-pitch.
