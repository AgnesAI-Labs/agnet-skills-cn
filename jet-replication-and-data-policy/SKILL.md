---
name: "jet-replication-and-data-policy"
name_ar: "سياسة التكرار والبيانات — JET"
description: >-
  Use when handling the Journal of Economic Theory (JET) data/code expectations — JET is theorem-proof oriented, but Elsevier Option C applies when research data exist: deposit/cite/link data in a repository or explain why sharing is not possible. Focuses on reproducible computation when a paper has any, plus generative-AI disclosure. Light by design.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jet
  - replication
  - data
  - policy
examples:
  - Use jet replication and data policy for this task
  - Help me apply jet replication and data policy to my current project
name_zh: "《Journal of Economic Theory》数据与复现代码政策"
description_ar: "استخدمها عند التعامل مع توقعات البيانات/الكود في Journal of Economic Theory (JET) — JET موجهة للمبرهنات والبراهين، لكن خيار Elsevier C ينطبق عند وجود بيانات بحث: أودع/استشهد/اربط البيانات في مستودع أو اشرح لماذا لا يمكن مشاركتها. تركّز على الحوسبة القابلة للتكرار عندما تحتوي الورقة عليها، إضافة إلى إفصاح الذكاء الاصطناعي التوليدي. خفيفة بالتصميم."
description_zh: "处理《Journal of Economic Theory》的数据代码期望：纯理论论文无强制复现档案，但涉及研究数据时按 Elsevier Option C 存入仓库并引用或说明无法共享的原因，同时做好生成式 AI 使用披露。"
examples_zh:
  - "我的 JET 论文有数值模拟，该怎么按 Elsevier Option C 处理数据和代码"
  - "JET 投稿时的生成式 AI 使用披露该怎么写"
examples_ar:
  - "استخدم سياسة التكرار والبيانات — JET لهذه المهمة"
  - "ساعدني في تطبيق سياسة التكرار والبيانات — JET على مشروعي الحالي"
---

# Replication & Data Policy (jet-replication-and-data-policy)

## When to trigger

- Your JET paper includes numerical examples, simulations, or computed results and you want to share
  them well
- You are checking what JET requires for data/code at submission or acceptance
- You need to get the generative-AI disclosure right

## What JET actually requires

- **No journal-run replication archive.** Unlike empirical AEA / Econometric Society journals, JET has
  no JAE-Data-Archive-style replication archive. Most JET papers are pure theory, so the main
  reproducibility object is the proof and any supplementary appendix.
- **Elsevier Option C applies when research data exist.** Deposit research data in a relevant
  repository and cite/link it, or state why the data cannot be shared. Data statements are supported
  in the submission flow and appear with the published article.
- **Pure theorem papers still need a clear statement.** If there are no external research data and no
  computation, say so plainly. If there are numerical examples, simulations, or computer-assisted
  proof steps, make those artifacts reproducible and link/deposit them where appropriate.
- **Generative-AI disclosure is required:** authors must declare any use of generative AI in manuscript
  preparation **at submission**. Reviewers and editors are **prohibited** from using generative-AI tools
  during evaluation.

## Reproducible-computation playbook (when the paper has computation)

JET's Option C rule is data-focused, but for a theory paper any numerical content should still be
reproducible because it strengthens the paper and pre-empts referee doubt:

- [ ] One **master script** regenerates every reported number, table, and figure from scratch
- [ ] Environment pinned (`requirements.txt`, `Project.toml`/`Manifest.toml`, recorded toolbox versions)
- [ ] **Seeds set and reported** for any stochastic illustration
- [ ] A short README mapping each script to the theorem/figure it supports
- [ ] If shared, choose **one** channel (repo link / Mendeley Data / Data in Brief) and link it in the
      data statement

## What to package, by content type

| Computational content in the paper | Artifact worth sharing | Channel that fits |
|---|---|---|
| Symbolic verification of closed forms (e.g., checking eq. (7) of a screening model) | one SymPy/Mathematica script per theorem | repo link in the data statement |
| Counterexample found by search | the search code plus a certificate script confirming the final example violates the conclusion | repo; the certificate logic also goes in the paper |
| Computed equilibria (e.g., a numerical fixed point for a dynamic-contract example) | solver script with tolerances and pinned environment | repo or Mendeley Data |
| Experimental/empirical test of the theory (rare at JET) | data, cleaning, and analysis scripts | repository / Mendeley Data / Data in Brief, with Option C statement |
| Pure theory, no computation | no archive to manufacture | no-data statement |

## Supplementary-appendix culture (the theory analogue of replication)

- At a theorem-proof journal, the unit of "replication" is the **omitted proof**, not a dataset.
  Long technical arguments go to an online appendix / supplementary file the referee can read.
- Make the supplementary appendix **self-contained in notation** and citable by numbered
  cross-references from the main text (e.g., "Appendix S.2"), so checking it never requires
  re-deriving the body.
- If any proof step is **computer-assisted** — exhaustive finite-case checking, interval
  arithmetic, symbolic simplification — say so inside the proof and ship the checker; the step is
  only as credible as a referee's ability to re-run it.
- Where the proofs live (in-PDF appendix vs separate supplementary file) varies; confirm against
  the journal's current author guidelines before splitting files.

## Companion README template

```text
README — companion code for "<title>" (JET submission)
verify_thm2_bound.py     → re-derives eq. (7)–(9); confirms the Theorem 2 bound is attained (Example 1)
search_counterexample.jl → finds the Example 3 economy; seed 20250114; runtime < 1 min
check_thm4_cases.py      → exhaustive check of the 12 finite cases cited in Appendix B, Step 3
env: requirements.txt / Manifest.toml (pinned)
Every reported number in the paper appears in the output of exactly one script above.
```

## Anti-patterns

- Assuming JET has a journal-run replication archive — it does not
- Treating Option C as optional when the manuscript uses shareable research data
- Reporting computed numbers no script can reproduce
- Omitting the generative-AI declaration at submission
- Treating the optional data statement as a substitute for a checkable proof — the proof carries the paper

## Output format

```
【Has data/computation?】none / data / computation / both
【Option C】repository citation/link, or no-data/cannot-share statement? [Y/N]
【Reproducible】master script + pinned env + seeds + README? [Y/N]
【AI disclosure】declared at submission? [Y/N]
【Next】jet-submission
```
