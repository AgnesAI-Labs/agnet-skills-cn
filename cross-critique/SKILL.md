---
name: "cross-critique"
name_zh: "交叉批判评议"
description: "Use when independent proposals on a contested decision need cross-critique before choosing, reusing the original authors. Not for parallel multi-stance investigation: use council."
description_zh: "适用于对争议决策的独立提案在选定前需要交叉批判、且沿用原提案作者时。不适用于并行多立场调查（用 council）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "cross"
  - "critique"
  - "development"
examples:
  - "Use cross critique for this task"
  - "Help me apply cross critique to my current project"
examples_zh:
  - "使用交叉批判评议处理此任务"
  - "帮助我将交叉批判评议应用到当前项目中"
---

# Cross critique

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Use this when a contested decision already has two or more independent proposals on the table and their authors need to pressure-test each other before anyone chooses. Round one produced the proposals in isolation; round two reuses the same authors so each proposal gets attacked by people who did the homework. Round two is the original authors' cross-examination, not an independent review, and does not satisfy an isolation requirement. The final ranking goes to a separate anonymous judge.

The round stays conversational and read-only: no repo, file, or remote mutation. If the proposals already strongly agree, or the question has an objective answer verifiable directly, stop and say so. A second round would then spend latency and tokens to resolve no real disagreement.

## What must already exist

- At least two proposals from an independent first round: the authors did not see each other's work. Without that independence the diversity round two needs is already lost, so require a fresh independent round instead of proceeding.
- The contested decision question and its decision criteria.
- Access to the same subagents that wrote round one, so each keeps its investigation context. If one is unavailable, seed a replacement with that proposal's context and flag the reduced fidelity in the synthesis.
- A final judge who wrote none of the proposals.

## Circulating the proposals

Boil each proposal down to its core recommendation and reasoning (not full transcripts) and label them neutrally (Proposal A, B, C), anonymizing authorship where practical so confidence of tone does not turn into bandwagon bias. Send each author only the other proposals, never their own.

## Collecting the critiques

Ask each author to assess every alternative on four points: what it gets right and where it beats the author's own approach; its risks, edge cases, hidden costs, and wrong assumptions; whether it changes the author's recommendation and why; and a final ranking with confidence. Insist on both pros and cons, because a critique that credits a rival's strengths is worth more than a reflexive defense. If a critique comes back thin or unsupported, follow up with that same author; if a second attempt still yields nothing substantive, mark that contribution non-convergent and proceed with the rest, noting the gap.

## Final judge

Anonymize the proposals and give the ranked pool and evidence only to a new read-only judge who wrote none of the proposals, preserving anonymity. Send a neutral brief, criteria and referenced paths only: the labeled proposals, the authors' rankings and objections with author identities and confidence wording removed, the decision criteria, and the referenced evidence; strip author rationale and your own preference. Never fork or resume one of the proposal authors as the judge, and never self-review. Record two-axis isolation: `parent-turn: verified` or `parent-turn: unverified`, and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. If the judge fails, times out, or returns empty, retry once with a new read-only reviewer; if the retry fails or no worker can run, record the final ranking `not run` and report no recommendation. The judge owns the final recommendation and ranking; the parent reports them without re-ranking.

## Synthesizing by survival

Report the final judge's ranking, which weighs evidence quality, not vote count. Then show where the original authors converged or changed their minds after seeing each other's work (a cross-examination signal, not independent confirmation), the most incisive objection raised against each option, why the ranked option best survives critique against the decision criteria, and what disagreement, confidence limits, and material unknowns remain. Never present the round as converged while objections stand unresolved.

## What you hand back

A conversational synthesis with the final recommendation and ranking from the separate judge (or `not run`), where the original authors converged or changed their minds in their Round 2 cross-examination, the strongest objection raised and whether it is decisive, why the recommended option survives critique against the decision criteria, remaining risks, unknowns, confidence, and the judge's two-axis isolation (`parent-turn: verified | unverified`; `host-instructions: excluded | leaked (<carrier>)`). No repo mutation.
