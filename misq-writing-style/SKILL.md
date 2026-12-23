---
name: "misq-writing-style"
name_ar: "أسلوب الكتابة في MISQ"
description: >-
  Use when polishing the prose of a MIS Quarterly manuscript — front-loading the IS contribution, writing for an interdisciplinary IS audience that spans four traditions, applying APA 7th / MISQ Style Guide conventions (including MISQ's lead-with-the-information in-text citation style, heading format, and 5–10 keywords), and keeping the manuscript inside its page limit. Late-stage polish; do not invoke while the contribution is unsettled.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - misq
  - style
examples:
  - Use misq writing style for this task
  - Help me apply misq writing style to my current project
name_zh: "《MIS Quarterly》写作规范"
description_ar: "استخدمه عند تلميع نثر مخطوطة MIS Quarterly — تقديم مساهمة نظم المعلومات في المقدمة، والكتابة لجمهور متعدد التخصصات في نظم المعلومات يمتد عبر أربعة تقاليد، وتطبيق أعراف APA 7 / MISQ Style Guide (بما يشمل أسلوب استشهاد MISQ الذي يبدأ بالمعلومة، وتنسيق العناوين، و5–10 كلمات مفتاحية)، وإبقاء المخطوطة ضمن حد صفحاتها. تلميع متأخر؛ لا تستدعيه قبل استقرار المساهمة."
description_zh: "打磨 MISQ 稿件文字：把 IS 贡献前置，面向横跨四种研究传统的跨学科读者写作，遵循 APA 第 7 版与 MISQ 风格指南（含正文引用的 lead-with-the-information 体例、标题格式和 5–10 个关键词），并把篇幅压回类别页数限制内。"
examples_zh:
  - "帮我把 MISQ 论文的引言改成贡献前置，让非本传统读者也能看懂 IT 产物的作用"
  - "按 MISQ 风格指南和 APA 7 检查我的正文引用、标题层级和关键词"
examples_ar:
  - "استخدم أسلوب الكتابة في MISQ لهذه المهمة"
  - "ساعدني في تطبيق أسلوب الكتابة في MISQ على مشروعي الحالي"
---

# Writing Style (misq-writing-style)

## When to trigger

- Prose is jargon-heavy, passive, or buries the IS contribution
- Citations/headings do not match APA 7th or the MISQ Style Guide
- The manuscript exceeds the category page limit
- You are finalizing the first page (title, abstract, keywords)

## Write for an interdisciplinary IS audience

MISQ readers come from all four traditions — behavioral, design science, economics, and organizational. A behavioral reader may not share an econometrician's vocabulary, and vice versa. Define tradition-specific terms on first use, state the IT artifact and the contribution in plain language up front, and avoid in-group jargon that only one subfield will parse. Front-load the argument: by the end of the introduction the reader should know the IS phenomenon, the artifact's role, the approach, and the contribution.

## Apply the MISQ Style Guide and APA 7th

- **Citations/references:** APA 7th edition. Note the MISQ convention that **in-text citations lead with the cited information, not the author name** — e.g., "... the best team in the nation (Smith & Jones, 1997)" rather than "Smith and Jones (1997) found...". Reconcile your reference manager's output to this.
- **Headings:** major heads bold, all caps, centered; subheads in title case.
- **First page:** title, abstract, and **5–10 specific keywords**. (The exact abstract word cap is 待核实; keep the abstract tight and concrete.)
- **File:** prepared with the MISQ Word or LaTeX manuscript template per the submission guidelines (Times New Roman 12pt, double-spaced).

## Respect the page limit while editing

The page limit counts everything (text, tables, figures, references, appendices) and over-length manuscripts are returned. Editing for style here doubles as editing for length: cut redundancy, fold overlapping paragraphs, and tighten methods boilerplate so the contribution — not filler — fills the budget.

## Keep anonymity in the prose

MISQ uses double-anonymous review and the manuscript must contain no identifying information. While polishing, scrub self-identifying citations ("in our prior work [Author, 2021]"), acknowledgements, grant numbers, and identifying dataset/site names from the main file.

## Checklist

- [ ] Contribution and IT artifact stated plainly in the introduction
- [ ] Tradition-specific jargon defined; readable across the four IS traditions
- [ ] APA 7th references; in-text citations lead with the information, not the author
- [ ] Major heads bold/all caps/centered; subheads title case
- [ ] First page has title, abstract, and 5–10 specific keywords
- [ ] Within the category page limit; no identifying information in the file

## Anti-patterns

- A buried contribution that surfaces only in the discussion.
- Author-led citation phrasing throughout, against MISQ's lead-with-the-information style.
- Subfield jargon that locks out three of the four IS traditions.
- Trimming substance instead of redundancy to meet the page limit.


## Style execution pass for MIS Quarterly

Use this as a second-pass capability check. First lock the IS phenomenon, artifact/platform, theory mechanism, design or empirical warrant, and managerial implication; then test whether the manuscript addresses information-systems reviewers who expect strong IS theory, digital artifact or platform grounding, and evidence with organizational consequence.

- **Primary move:** Rewrite the opening and transitions so the venue-level claim, evidence object, and contribution are visible before technical detail.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against Information Systems Research for quantitative IS, Journal of Management Information Systems for applied systems, Management Science for broader OR/MS; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Front-loading】contribution + artifact in intro: yes/fix
【Audience readability】jargon defined across traditions: yes/fix
【APA7 / MISQ style】citations/headings/keywords: pass/issues
【Length & anonymity】within limit; no identifiers: yes/fix
【Next step】misq-submission
```
