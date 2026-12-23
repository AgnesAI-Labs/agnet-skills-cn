---
name: workflow-automator
name_ar: "أتمتة سير العمل"
description: >-
  Takes a manual business workflow description and designs the automated
  version. Maps current steps, handoffs, decision points, and bottlenecks.
  Designs automated flow with triggers, conditions, actions, and error handling.
  Outputs workflow-automation.md with before/after Mermaid diagrams, tool
  recommendations, implementation steps, and time savings estimate.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - workflow
  - automator
examples:
  - Use workflow automator for this task
  - Help me apply workflow automator to my current project
name_zh: "业务流程自动化设计"
description_ar: "يأخذ وصف سير عمل أعمال يدويًا ويصمم النسخة المؤتمتة. يرسم الخطوات الحالية والتسليمات ونقاط القرار وعنق الزجاجة. يصمم التدفق المؤتمت مع المحفزات والشروط والإجراءات ومعالجة الأخطاء. يخرج workflow-automation.md مع مخططات Mermaid قبل/بعد، وتوصيات الأدوات، وخطوات التنفيذ، وتقدير الوقت الموفر."
description_zh: >-
  根据手动业务流程描述设计自动化方案，梳理现有步骤、交接、决策点和瓶颈，并给出触发器、条件、动作与异常处理设计及前后对比图。
examples_zh:
  - "把这个报销审批的手动流程设计成自动化工作流"
  - "分析我们客户入驻流程的瓶颈并给出自动化方案和耗时预估"
examples_ar:
  - "استخدم أتمتة سير العمل لهذه المهمة"
  - "ساعدني في تطبيق أتمتة سير العمل على مشروعي الحالي"
---

# Workflow Automator

Transform a manual business workflow into an optimized automated system: map how work gets done today, then design a complete automated replacement with triggers, conditions, actions, branching, and error handling. Deliver a comprehensive `workflow-automation.md`.

## Contents

- `references/intake.md` -- What to gather and how to ask for missing detail
- `references/analysis-framework.md` -- Current-state mapping, pain-point scoring, decision and handoff analysis
- `references/automation-design.md` -- Triggers, actions, branching, parallelism, error handling, human-in-the-loop templates
- `references/tool-recommendations.md` -- Platform decision matrix and when to recommend each tool
- `references/output-template.md` -- Full `workflow-automation.md` structure to fill in
- `references/diagram-and-estimation-standards.md` -- Mermaid conventions and time/ROI estimation rules

## Workflow

1. **Intake.** Gather a complete description of the manual workflow: who, what, when, where, how long, what fails, how often, what volume. When the description is brief or partial, ask all clarifying questions in one organized message, then proceed. See `references/intake.md`.
2. **Map the current state.** Document every step, actor, handoff, decision point, wait time, and failure mode in a structured table; classify each step. See `references/analysis-framework.md`.
3. **Identify pain points.** Score each step on automation potential, impact, and risk. Surface bottlenecks, redundant steps, error-prone handoffs, and wasted time. See `references/analysis-framework.md`.
4. **Design the automated flow.** Define triggers, action specs, decision gates, parallel blocks, human checkpoints, and three-level error handling. See `references/automation-design.md`.
5. **Recommend tools.** Evaluate Zapier, Make, n8n, custom code, and Power Automate against this workflow; recommend a primary platform and any hybrid architecture. See `references/tool-recommendations.md`.
6. **Estimate impact.** Calculate conservative time savings, error reduction, throughput gain, cost, and ROI period. See `references/diagram-and-estimation-standards.md`.
7. **Deliver.** Generate the full `workflow-automation.md` in the current working directory, including both before and after Mermaid diagrams and the time-savings table. See `references/output-template.md` and `references/diagram-and-estimation-standards.md`.

## Output Rules

- Always generate the full document, not a summary or abbreviated version. Make it self-contained enough to implement from alone.
- Always include both Mermaid diagrams (current state and automated state) and the quantified time-savings table.
- Use no emojis anywhere in the output.

## Quality Checklist

Before delivering, verify:

- [ ] Every manual step is mapped
- [ ] Every decision point has explicit logic
- [ ] Every handoff is analyzed
- [ ] The automated flow handles all identified failure modes
- [ ] Error handling exists at step, flow, and system levels
- [ ] Human-in-the-loop checkpoints exist for high-risk decisions
- [ ] Tool recommendations are justified with specific criteria
- [ ] Time savings estimates are conservative and show the math
- [ ] Cost analysis includes all ongoing costs
- [ ] Implementation is phased with quick wins first
- [ ] Both Mermaid diagrams render correctly
- [ ] The document is self-contained and actionable
- [ ] No emojis are used anywhere in the output
