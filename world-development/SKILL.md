---
name: "world-development"
name_ar: "مجلة World Development"
description: >-
  Use when targeting World Development or deciding whether a development-studies manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - world
  - development
examples:
  - Use world development for this task
  - Help me apply world development to my current project
name_zh: "《World Development》期刊匹配"
description_ar: "يُستخدم عند الاستهداف لمجلة World Development أو عند تحديد ما إذا كانت مخطوطة دراسات تنمية تناسب هذا المنفذ. يرمّز ملاءمة المجلة والتأطير ومعيار المنهج والأدلة والأسلوب الداخلي وإعادة الفحص الرسمي للتقديم واستدلالات الرفض المكتبي."
description_zh: "判断发展研究稿件是否适合 Elsevier 的多学科期刊《World Development》，按其涵盖贫困、制度、健康、环境、治理等全球南方议题的定位检查框架、方法证据与直接拒稿风险。"
examples_zh:
  - "帮我判断这个农村治理研究是投 World Development 还是 Journal of Development Studies"
  - "World Development 是多学科期刊，帮我看看引言能不能打动非经济学审稿人"
examples_ar:
  - "استخدم مجلة World Development لهذه المهمة"
  - "ساعدني في تطبيق مجلة World Development على مشروعي الحالي"
---

# World Development (world-development)

## Journal positioning

World Development is a leading multidisciplinary development-studies journal, not a pure economics journal. It publishes policy-engaged work on poverty, inequality, institutions, health, education, agriculture, environment, conflict, and governance across the global South, drawing on economics, political science, sociology, geography, and other social sciences. What wins here is a paper that advances understanding of a real development problem and speaks to policy and practice, whether the evidence is quantitative, qualitative, or mixed. The readership is interdisciplinary development scholars and practitioners, so a narrowly technical econ paper with no development substance is a poor fit.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Elsevier / journal site and the submission system.

## When to trigger

- The author names World Development as the target venue.
- A development paper sits between economics and the wider social sciences and the author is unsure whether to aim for an econ field journal or a development-studies venue.
- A general applied or qualitative manuscript needs re-framing around a development problem and a policy-relevant contribution.
- The author needs World Development's desk-reject risks and a credible development / field alternative list.

## Scope & topic fit

- Poverty, inequality, livelihoods, and human development outcomes in low- and middle-income countries.
- Institutions, governance, political economy of development, aid, and state capacity.
- Agriculture, food security, rural development, land, and natural-resource management.
- Health, education, gender, migration, and social policy in development contexts.
- Environment, climate, and sustainability as they intersect with development and poverty.
- Both rigorous quantitative work and serious qualitative / mixed-methods studies are in scope.

## Method & evidence bar

- Methodological pluralism is genuine: causal-inference econometrics, structural work, qualitative case studies, ethnography, and mixed methods are all publishable if rigorous in their own tradition.
- Quantitative claims still need credible identification or honest acknowledgment of limits; descriptive work must be transparent and well-measured.
- Qualitative work needs explicit design, sampling logic, and analytic transparency — not anecdote.
- The development contribution must be clear: a result that informs how a development problem is understood or addressed, not a method demonstration.
- Context matters; the paper should engage the relevant country / regional and cross-disciplinary literature, not just the economics frontier.

## Structure & house style

- The introduction should frame a development problem, its policy stakes, and the specific gap the paper fills for a multidisciplinary audience.
- State the contribution in substantive development terms and connect findings to policy or practice without overclaiming causality.
- Engage literatures beyond economics where relevant; signpost the disciplinary lens clearly.
- Abstracts and keywords are used for an interdisciplinary readership; check current structured-abstract and keyword conventions.
- Online appendices carry secondary material; figures and tables should be legible to non-specialists.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Search the live site for "World Development submission guidelines / guide for authors" and follow the current Elsevier version, not a third-party copy.
- Re-check word/figure limits, abstract and keyword format, reference style, declaration of interests, and any structured-abstract requirement.
- Re-check the current research-data and code availability policy, ethics/IRB and informed-consent expectations for human-subjects fieldwork.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this paper matters to a multidisciplinary development readership, not just to economists.
- [ ] The contribution is stated as a development insight / mechanism / measurement, not as statistical significance.
- [ ] The introduction positions the paper against recent development-studies and field literature, including non-economics work where relevant.
- [ ] Methods are rigorous within their tradition and honest about limits; ethics and data policy are satisfied.
- [ ] Findings connect explicitly to policy or practice without overclaiming.

## Common desk-reject triggers

- A purely technical econometrics or theory paper with no development substance or policy relevance.
- "First study of X in country Y" with no conceptual, methodological, or policy advance.
- Causal language unsupported by the design; correlations dressed as effects.
- A high-income-country paper with no global-development angle.
- Qualitative work without transparent design or that reads as anecdote.

## Re-routing decision

- Strong development economics with sharp identification → `journal-of-development-economics` or `world-bank-economic-review`; broader top-5 general interest → `american-economic-review`.
- Open-economy macro / crises / capital flows in developing countries → `imf-economic-review` or `journal-of-international-economics`.
- Public-policy-facing applied economics → `journal-of-public-economics` or `economic-policy`.
- Spatial / regional / agglomeration framing → `journal-of-economic-geography`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] World Development
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the development contribution and method rigor clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / abstract-keywords / data policy / ethics / limits>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
