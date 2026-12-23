---
name: contact-hunter
name_ar: "صائد جهات الاتصال"
description: >-
  Search and extract contact information for people or companies including
  names, phone numbers, emails, job titles, and LinkedIn profiles. Aggregates
  data from multiple sources and provides enriched contact details. Use when
  users need to find contact information, build prospect lists, or enrich
  existing contact data.
author: OneWave-AI
version: 1.0.0
license: MIT
category: data
category_name: Data Analysis
category_name_zh: 数据分析
category_name_ar: "تحليل البيانات"
tags:
  - contact
  - hunter
examples:
  - Use contact hunter for this task
  - Help me apply contact hunter to my current project
name_zh: "联系人信息查找"
description_ar: "ابحث واستخرج معلومات الاتصال للأشخاص أو الشركات بما في ذلك الأسماء وأرقام الهواتف وعناوين البريد الإلكتروني والمسميات الوظيفية وملفات LinkedIn. يجمع البيانات من مصادر متعددة ويوفر تفاصيل اتصال مُثراة. استخدمه عندما يحتاج المستخدمون إلى إيجاد معلومات الاتصال أو بناء قوائم عملاء محتملين أو إثراء بيانات الاتصال الحالية."
description_zh: >-
  从多个公开来源搜索并补充个人或公司的联系方式，包括姓名、电话、邮箱、职位和 LinkedIn 资料，并附完整来源标注。
examples_zh:
  - "帮我找一下这家公司 CTO 的邮箱和 LinkedIn"
  - "把这批潜在客户名单补全联系人和职位信息"
examples_ar:
  - "استخدم صائد جهات الاتصال لهذه المهمة"
  - "ساعدني في تطبيق صائد جهات الاتصال على مشروعي الحالي"
---

# Contact Hunter

Find and enrich publicly available contact information from multiple sources with full source attribution.

This skill guides the search process and organizes results. It does not directly access paid APIs; it produces structured queries, suggests where to look, then validates and formats what is found.

## Contents
- `references/search-queries.md` — per-target search briefs and reusable query patterns
- `references/output-templates.md` — data collection template, contact card, bulk CSV, email-pattern report, export formats
- `references/compliance.md` — allowed/not-allowed rules, best practices, verification steps

## Workflow

1. Identify the search type: person, company, role, email verification, or bulk enrichment.

2. Gather search parameters: name, company, job title, location, industry, LinkedIn URL, email domain, and any other identifiers.

3. Select sources to check: LinkedIn, company website (About/Team/Contact/Leadership), GitHub (developers), Twitter/X, professional directories, public databases, and any paid tools the user has access to (ZoomInfo, Apollo.io, Hunter.io, RocketReach).

4. Build the search plan using the query patterns in `references/search-queries.md`. Produce a per-target brief with LinkedIn, Google, company-website, email-pattern, and GitHub queries.

5. Detect the company email pattern from confirmed addresses, then derive candidate emails. See the email-pattern report in `references/output-templates.md`.

6. Collect and verify results. Cross-reference multiple sources and run the verification steps in `references/compliance.md` before recording any field.

7. Format output using the templates in `references/output-templates.md`: data collection template, individual contact card, or bulk CSV. Export as CSV, JSON, vCard, or CRM-specific CSV (Salesforce, HubSpot) as requested.

8. For enrichment of existing contacts, refresh: current job title, company changes, updated contact info, social profiles, company information, reporting structure, and recent activity.

## Quality bar

Ensure every contact record includes all available fields, cites its sources, carries a confidence/verification level and freshness date, follows data-privacy law, is formatted consistently, notes contact preferences, provides role context (tenure, team), flags uncertainties, and suggests verification steps. Operate only within the rules in `references/compliance.md`.

## Example triggers
- "Find the VP of Sales at Acme Corp"
- "Get contact info for John Smith at Microsoft"
- "Find engineering managers at Stripe"
- "Enrich this list of contacts with emails"
- "What's the email pattern at Google?"
- "Find the marketing team at HubSpot"
