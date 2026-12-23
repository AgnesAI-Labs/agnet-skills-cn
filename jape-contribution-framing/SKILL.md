---
name: "jape-contribution-framing"
name_ar: "تأطير المساهمة لـ JAE"
description: >-
  Use when framing the headline contribution of a Journal of Applied Econometrics (JAE) manuscript — as an empirical application on real data whose results are replicable, rather than a pure-theory advance. Calibrates claims to what the data and design support and compresses into the 100-word summary.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - jape
  - contribution
  - framing
examples:
  - Use jape contribution framing for this task
  - Help me apply jape contribution framing to my current project
name_zh: "《Journal of Applied Econometrics》贡献凝练"
description_ar: "يُستخدم عند تأطير المساهمة الرئيسية لمخطوطة في Journal of Applied Econometrics (JAE) — كتطبيق تجريبي على بيانات حقيقية نتائجه قابلة للتكرار، لا كتقدم نظري بحت. يعاير الادعاءات بما تدعمه البيانات والتصميم ويضغطها في الملخص المحدد بـ 100 كلمة."
description_zh: "为《Journal of Applied Econometrics》稿件凝练贡献，将其定位为基于真实数据、结果可复现的实证应用，而非纯理论推进，并把表述压缩进 100 词摘要中。"
examples_zh:
  - "帮我把这篇应用计量论文的贡献写成可复现真实数据应用，并压缩到 100 词摘要"
  - "我的应用计量论文结论说得太满，帮我按数据和设计能支持的程度校准贡献"
examples_ar:
  - "استخدم تأطير المساهمة لـ JAE لهذه المهمة"
  - "ساعدني في تطبيق تأطير المساهمة لـ JAE على مشروعي الحالي"
---

# Contribution Framing for JAE (jape-contribution-framing)

## When to trigger

- Writing or sharpening the contribution paragraph and the 100-word summary
- Deciding how strongly to claim, given the design and the real data
- Aligning the framing with JAE's applied, replicable identity

## Frame the contribution the JAE way

JAE rewards a contribution that is an **application on real data** with **replicable** results: here is a substantive question, here is a credible empirical strategy applied to real data, here is what we find, and every number can be regenerated from the data and code we deposit. Acceptable types:

- A **new empirical finding** on an economic question via a credible design;
- A **methodological application** — adapting or stress-testing a technique on real data, with the application (not the theorem) as the contribution;
- A **replication** that confirms, qualifies, or overturns published results (Replication Article track).

Pure theoretical novelty ("we prove a new asymptotic result") is **not** the JAE contribution; if you have method development, frame the *real-data demonstration* as the payoff.

## Calibrate the claim

Applied-econometrics referees punish over-claiming. The contribution must not exceed what the design and data support — distinguish association from causal effect, note external-validity limits, and let **replicability** carry weight: a modest reproducible finding beats an overclaimed fragile one.

## Fit the 100-word summary

The contribution must compress into a **summary of ≤ 100 words containing no citations**, understandable on its own (see `jape-writing-style`). Draft the one-sentence contribution first, expand into the summary, then back-check against the results.

## Desk-level signals the JAE editor screens for

Before any referee sees the paper, the editorial screen looks for the venue's identity markers. Put them where they are found fast:

| Signal | Where it must appear | Risk if missing |
| --- | --- | --- |
| Real data named (source, span, frequency, N) | First two pages | Read as a theory paper mis-sent to an applied journal |
| Econometric lesson (when/why the method matters *here*) | Contribution paragraph | "Estimator demo without an applied payoff" |
| Replication commitment (deposit to the JAE Data Archive) | Intro or data section | Doubt about reproducibility — fatal at this venue |
| Claim calibrated to design (causal vs. associational) | Contribution paragraph | Over-claiming flag from applied-econometrics referees |

## Worked vignette: framing an exchange-rate pass-through paper

Illustrative numbers only. Draft claim: "We show import prices respond incompletely to exchange rates." Too thin for JAE. Reframed: "Using monthly import-price micro data on 1,900 product lines (2002–2023), we estimate 12-month pass-through of 0.31 (HAC s.e. 0.06) — roughly half the aggregate consensus — and show the gap closes once invoicing-currency composition is held fixed; all series and programs will be deposited in the JAE Data Archive." This names the data, the inference, the quantitative finding, the econometric lesson (aggregation bias in pass-through regressions), and the replication hook — the elements a JAE contribution paragraph carries.

## Referee pushback on claims — venue-grade fixes

- "This is just estimator X applied to dataset Y." → State what the application *teaches*: a conclusion that flips, an inference pitfall exposed, a method stress-tested where its assumptions actually bind, and why the lesson travels beyond this one dataset.
- "Causal language outruns the design." → Downgrade the verbs or add the design-based test; never argue rhetoric at JAE — add a reproducible diagnostic instead.
- "Why JAE and not a field journal?" → If deleting the methods section would leave the paper readable, the econometric lesson is missing; sharpen it before resubmitting anywhere.

## Calibration: accepted-paper contribution texture

Hedged from public JAE issues rather than internal data: accepted papers tend to state the contribution within the first two pages, quantify the headline estimate with its standard error early, and spend a sentence on portability — why the approach generalizes past this application. Confirm current scope wording against the journal's author guidelines.

## Output format

```
【Type】new finding / method application / replication
【Claim】associational / causal — matches design? [Y/N]
【Replicable hook】stated? [Y/N]
【Summary fit】≤100 words, no citations, self-contained? [Y/N]
【Lesson】econometric takeaway travels beyond this dataset? [Y/N]
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — summary cap and scope sources
