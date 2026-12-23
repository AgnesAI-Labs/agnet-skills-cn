---
name: "aaai-writing-style"
name_ar: "أسلوب الكتابة AAAI"
description: >-
  Use when revising an AAAI manuscript for broad-AI-audience fit, a first-page contribution statement legible to non-specialist Phase-1 reviewers, two-column readability, concise novelty claims, reproducibility-checklist alignment, hedged limitations and ethics, and policy-aware framing of AI-system and capability claims.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aaai
  - style
examples:
  - Use aaai writing style for this task
  - Help me apply aaai writing style to my current project
name_zh: "AAAI 写作规范"
description_ar: "يُستخدم عند مراجعة مخطوطة AAAI لتناسب جمهور الذكاء الاصطناعي الواسع، وبيان المساهمة في الصفحة الأولى الواضح لمحكمي المرحلة الأولى غير المتخصصين، وقابلية القراءة بعمودين، وادعاءات الأصالة الموجزة، ومواءمة قائمة فحص قابلية التكرار، والقيود والأخلاقيات بصيغة متحفظة، وتأطير واعٍ بالسياسات لادعاءات أنظمة الذكاء الاصطناعي وقدراته."
description_zh: "按 AAAI 面向广泛 AI 审稿人的口味修改论文写作：第一页清楚写出问题、贡献与证据，适配双栏排版，精简新颖性表述，与可复现性清单保持一致，并谨慎陈述局限、伦理和 AI 能力主张。"
examples_zh:
  - "帮我重写 AAAI 论文首页，让非本领域的审稿人一分钟内看懂贡献"
  - "这篇稿子里有「接近人类水平」的说法，按 AAAI 风格该怎么改得更审慎？"
examples_ar:
  - "استخدم أسلوب الكتابة AAAI لهذه المهمة"
  - "ساعدني في تطبيق أسلوب الكتابة AAAI على مشروعي الحالي"
---

# AAAI Writing Style

Use this to make a technically sound draft readable to a broad AI program committee. AAAI rewards
clear AI contribution, not only subfield-specific benchmark wins.

## AAAI framing

- State the AI problem, the new capability or insight, and the evidence in the first page.
- Make clear whether the contribution is method, theory, system, benchmark, dataset, evaluation,
  human-AI interaction, social impact, or alignment.
- Explain why the result matters outside a single dataset or implementation.
- Keep claims aligned with the reproducibility checklist and supplementary evidence.
- Discuss limitations and ethical considerations when the method affects people, safety, privacy,
  fairness, security, or social impact.

## Two-column readability

- Use figures and tables as decision aids, not decoration.
- Keep notation lightweight and define it near first use.
- Use compact related-work contrasts instead of long literature catalogues.
- Make the Phase 1 summary easy: problem, method, evidence, limitation, checklist compliance.
- Avoid unsupported "general intelligence", "human-level", or "safe" claims.

## Reading the paper as a Phase-1 reviewer

A non-specialist on AAAI's broad committee gives the first page a few minutes and decides whether the
paper is worth deeper reading. Write so that a planning or KR reviewer can summarize your learning
contribution, and vice versa. Audit the opening against what that reader needs to extract fast.

| First-page question | Reviewer extracts | Failure symptom |
| --- | --- | --- |
| What is the problem | one AI task statement | jargon with no anchor |
| What is new | the single contribution | a list, no headline |
| Why believe it | evidence in one line | "see Section 6" only |
| What are the limits | scope and caveat | silence or overclaim |

## Phrasing fixes that survive AAAI review

- Replace "we achieve state of the art" with the specific delta and the setting it holds in.
- Replace bare "safe" or "human-level" with a measured, scoped statement the evidence supports.
- Replace a long related-work catalogue with two or three sharp contrasts a non-specialist can follow.
- Tie every strong claim back to a checklist answer so rigor and prose agree.

## Worked vignette

A multi-agent paper opens with three paragraphs of game-theory notation before naming its
contribution. A vision reviewer cannot find the AI claim and is likely to stop. The fix rewrites
sentence one as the problem, sentence two as the new coordination mechanism, sentence three as the
one-line evidence, and a final clause scoping the result to the studied setting, all on page one.

## Output format

```text
[AAAI fit sentence] <one sentence>
[Contribution type] method / theory / system / benchmark / dataset / evaluation / social impact
[First-page fixes] <problem, method, evidence, limitation>
[Checklist alignment] pass / needs revision
[Overclaim risks] <claims to narrow or evidence to add>
```

