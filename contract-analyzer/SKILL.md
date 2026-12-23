---
name: contract-analyzer
name_ar: "محلل العقود"
description: >-
  Review contracts for concerning clauses, extract key terms, compare to
  standard terms, and flag unusual provisions. Use when user needs contract
  review, legal document analysis, or agreement evaluation.
author: OneWave-AI
version: 1.0.0
license: MIT
category: business
category_name: Business Operations
category_name_zh: 商业运营
category_name_ar: "عمليات الأعمال"
tags:
  - contract
  - analyzer
examples:
  - Use contract analyzer for this task
  - Help me apply contract analyzer to my current project
name_zh: "合同条款分析"
description_ar: "راجع العقود بحثاً عن بنود مقلقة، واستخرج المصطلحات الرئيسية، وقارن بالشروط القياسية، وأشر إلى الأحكام غير المعتادة. استخدمه عندما يحتاج المستخدم إلى مراجعة عقد أو تحليل وثيقة قانونية أو تقييم اتفاقية."
description_zh: >-
  审查合同中的风险条款，提取关键条款并与标准条款对比，标记异常约定并给出谈判建议，适用于各类协议评估。
examples_zh:
  - "帮我看看这份 NDA 里有没有对我不利的条款"
  - "分析一下这份自由职业合同，重点看知识产权和终止条款"
examples_ar:
  - "استخدم محلل العقود لهذه المهمة"
  - "ساعدني في تطبيق محلل العقود على مشروعي الحالي"
---

# Contract Analyzer

Review contracts to surface risks, key terms, and unusual provisions, then recommend negotiation actions.

## Contents
- `references/key-terms.md` -- full checklist of terms to extract by category
- `references/risk-flags.md` -- red/yellow flags, standards comparison, commonly missing clauses
- `references/output-template.md` -- the full analysis report format
- `references/examples.md` -- worked examples and best practices

## Workflow

1. Include this disclaimer in every output: "Legal Disclaimer: This is informational analysis only, not legal advice. Always consult with a qualified attorney for legal matters. Contract interpretation can be complex and jurisdiction-specific."
2. Identify the contract type (employment, independent contractor/freelance, NDA, service, partnership, software license, real estate, purchase).
3. Extract key terms across financial, duration/termination, intellectual property, liability/indemnification, and other critical categories. See `references/key-terms.md`.
4. Flag concerning clauses as red flags (high risk) or yellow flags (review carefully). See `references/risk-flags.md`.
5. Compare terms to industry standards: note deviations, one-sided provisions, and missing standard protections. See `references/risk-flags.md`.
6. Assess balance: determine whether obligations, penalties, and protections are reciprocal or favor one party.
7. Provide actionable recommendations: specific clauses to negotiate, alternative language, questions to ask, terms to add, and deal-breakers.
8. Format the report per `references/output-template.md`. For worked examples and best practices, see `references/examples.md`.
