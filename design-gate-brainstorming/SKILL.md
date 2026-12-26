---
name: "design-gate-brainstorming"
name_zh: "设计门禁头脑风暴"
description: "Use when creative work is requested with no approved design, or a raw idea or repository must be developed into an approved design document. Not for work with an approved design in context."
description_zh: "适用于创意工作尚无获批设计，或原始想法/仓库需要发展为获批设计文档时。不适用于上下文中已有获批设计的工作。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: creative
category_name: "Design & Creative"
category_name_zh: "设计创意"
tags:
  - "design"
  - "gate"
  - "brainstorming"
  - "creative"
examples:
  - "Use design gate brainstorming for this task"
  - "Help me apply design gate brainstorming to my current project"
examples_zh:
  - "使用设计门禁头脑风暴处理此任务"
  - "帮助我将设计门禁头脑风暴应用到当前项目中"
---

# Design gate brainstorming

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Creative work waits for an approved design. When a feature, component, or behavior change arrives with no approved design in context, stop before implementing and work the design first. If an approved design is already present, stand down, as this skill does not route.

Everything here is local and reversible. The idea path saves a design document. The architectural path writes a spec document and dispatches a read-only reviewer for it. The bounded path keeps the design in chat. The spike path produces a recommendation only, and any code it sketches is labeled throwaway. Opening a URL is a read, so never mutate a remote resource. Roll back by deleting the files this run wrote.

## Pick exactly one path

Name the path before doing anything else. When the request fits no single path, ask the user to choose rather than defaulting silently.

| Path | When it fits | What it produces |
|---|---|---|
| Idea | The input is a raw idea or a repository to develop, with no change to existing work named | A saved design document |
| Spike | The question is exploratory or the design space is unknown | A recommendation only, with any code labeled throwaway and never committed as durable work |
| Bounded | The change fits one component or a small, well understood surface | An in-chat design covering goal, constraints, key decisions, and open questions |
| Architectural | The change crosses module boundaries, alters a contract, or has durable blast radius | A spec document saved to a local file under the project, covering problem, constraints, design, alternatives considered, and risks |

## Work the idea path

Gather context from the supplied idea or repository. Name the problem, the intended audience, and the hard constraints first. Then enumerate candidate approaches, select the strongest against those constraints, and record why it won.

Draft the design document around problem, approach, scope, and open questions. Before saving anything, redaction-check the draft by scanning for secrets, credentials, and private data, and remove or redact every match. A draft that still contains a secret is never saved. Redact it or ask a human to remove it, then re-run the check.

Save the redaction-checked design to a local file. If the idea or repository is missing, stop and ask for it, and write no file. If the repository is unreadable or a URL open fails, record the gap, proceed with what is available, and mark the confidence tier down. If only some sections are complete, save just those, mark the incomplete ones explicitly, and never fabricate the rest.

## Work the architectural path

Dispatch a new read-only reviewer to judge the spec against its own acceptance criteria. Send a neutral brief, criteria and referenced paths only: the spec, its acceptance criteria, and its cited sources; strip author rationale and earlier verdicts unless the assignment audits a verdict. Never fork or resume a reviewer. Never self-review. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. If the reviewer fails, times out, or returns empty, retry once with a new worker; if the retry fails or no worker can run, record `not run`, block the dependent verdict, and report the missing review to the user instead of handing off the spec. Revise the spec against supported findings and dispatch a new reviewer for each revision; a spec that cannot reach a clean verdict is never handed off. Stop and report what blocks it instead.

## Close every path with approval

Present the result and ask the user for explicit approval before any implementation. The idea path closes with a summary of the saved design and its confidence tier.

Record the decision as approved, approved-with-changes, or rejected. Nothing implements until approval is recorded, and a rejection or change request means revising the design or recommendation and asking again, never implementing through it. On approval, the idea or architectural document is the completed design handoff artifact; the bounded path's approved in-chat design and the spike path's recommendation are themselves the terminal output.
