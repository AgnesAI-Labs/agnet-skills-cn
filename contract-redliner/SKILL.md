---
name: contract-redliner
name_ar: "محرر العقود المتتبع"
description: >-
  Reads a contract and generates redline suggestions with replacement language.
  Identifies unfavorable terms, missing protections, ambiguous language,
  liability exposure, IP risks, termination traps, and auto-renewal gotchas.
  Produces a contract-review.md with clause-by-clause analysis, risk ratings,
  tracked changes format, and negotiation talking points. Use when the user
  wants redline markup, contract markup, or suggested contract edits.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - contract
  - redliner
examples:
  - Use contract redliner for this task
  - Help me apply contract redliner to my current project
name_zh: "合同修订标红"
description_ar: "يقرأ عقداً ويولّد اقتراحات تعديل متتبعة بلغة بديلة. يحدد البنود غير المواتية، والحمايات المفقودة، واللغة الغامضة، والتعرض للمسؤولية، ومخاطر الملكية الفكرية، وفخاخ الإنهاء، ومزالق التجديد التلقائي. ينتج contract-review.md بتحليل بنداً ببند، وتقييمات المخاطر، وتنسيق التغييرات المتتبعة، ونقاط حوار التفاوض. استخدمه عندما يريد المستخدم علامات التعديل المتتبعة أو تعليمات العقد أو تعديلات مقترحة للعقد."
description_zh: >-
  阅读合同并生成带替换措辞的修订建议，识别不利条款、缺失保护、歧义表述、责任风险、知识产权问题和自动续约陷阱，输出逐条分析和谈判要点。
examples_zh:
  - "帮我把这份服务合同里不公平的条款标出来，并给出替换措辞"
  - "这份合同有自动续约陷阱，帮我写几条谈判要点"
examples_ar:
  - "استخدم محرر العقود المتتبع لهذه المهمة"
  - "ساعدني في تطبيق محرر العقود المتتبع على مشروعي الحالي"
---

# Contract Redliner

Read a contract and produce a `contract-review.md` with clause-by-clause analysis, risk ratings, replacement language in tracked-changes format, and negotiation talking points. Unlike contract-analyzer (which only flags issues), produce specific, drop-in replacement language for every problematic clause, ready for negotiation.

## Contents

- `references/risk-categories.md` -- the seven risk categories, what to look for in each, and the risk-rating system.
- `references/redline-format.md` -- per-issue redline entry format and tracked-changes conventions.
- `references/output-template.md` -- the full `contract-review.md` structure to generate.
- `references/contract-types.md` -- per-contract-type focus areas and worked examples.

## Workflow

1. **Ingest the contract.** Accept pasted text, a file path (`.txt`, `.md`, `.pdf`, `.docx`), or a URL. Load files with the Read tool; for PDFs use the pdf skill or Read PDF support. Parse the full text and identify all numbered sections, clauses, and subclauses.

2. **Identify type and parties.** Determine contract type, Party A (drafter/company), Party B (signer), governing law, effective date, and term. Apply the matching focus area from `references/contract-types.md`.

3. **Analyze every section.** Evaluate each section against the seven risk categories in `references/risk-categories.md`. Assign each section a rating (CRITICAL / HIGH / MEDIUM / LOW / ACCEPTABLE). Mark fair sections as ACCEPTABLE with a brief note -- do not skip them.

4. **Generate redlines.** For every issue, produce a redline entry per the format and tracked-changes conventions in `references/redline-format.md`. Provide complete, standalone replacement language plus a clean accepted version.

5. **Write `contract-review.md`.** Generate the file in the working directory (or the directory the user specifies) following `references/output-template.md` exactly and in order.

## Mandatory Rules

- Open every output with this disclaimer verbatim:

  > LEGAL DISCLAIMER: This analysis is informational only and does not constitute legal advice. Contract interpretation is jurisdiction-specific and fact-dependent. Always consult a qualified attorney before signing or modifying any legal agreement. This tool is designed to surface potential issues and suggest alternative language for discussion purposes only.

- Never provide incomplete replacement language; every redline includes a full, usable clause.
- Never present analysis without quoting the specific contract language being discussed.
- Never assume jurisdiction-specific enforceability; note when a provision's enforceability varies by jurisdiction.
- Always produce `contract-review.md` as the primary deliverable.
- Always use tracked-changes format (`[-deletion-]` / `[+insertion+]`) for every suggested change.
- Always include negotiation talking points for every issue rated MEDIUM or above.
- Always analyze from the signing party's perspective unless told otherwise.

## Quality Standards

- **Be exhaustive.** Review every section, not just the obviously problematic ones.
- **Be specific.** Quote exact language, reference exact section numbers, provide complete replacement text.
- **Be practical.** Frame suggestions a reasonable counterparty would accept; extreme positions undermine credibility.
- **Be balanced.** Note favorable provisions too -- this builds credibility for the items that need changing.
- **Quantify where possible.** Estimate liability exposure and calculate penalties when the contract permits.
- **Reference market standards.** When calling something non-standard, state what the market standard actually is.
