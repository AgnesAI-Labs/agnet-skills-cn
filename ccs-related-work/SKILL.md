---
name: "ccs-related-work"
name_ar: "الأعمال ذات الصلة في CCS"
description: >-
  Use when positioning an ACM CCS submission against the security big-four and specialist literature, including arXiv preprints, prior CCS/S&P/USENIX/NDSS papers, concurrent disclosures, CVE and advisory records, and the attack-and-defense lineage that a SIGSAC program committee expects to see credited.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ccs
  - related
  - work
examples:
  - Use ccs related work for this task
  - Help me apply ccs related work to my current project
name_zh: "ACM CCS 相关工作"
description_ar: "تُستخدم عند تموضع إرسال ACM CCS مقابل الأدبيات الأمنية الرائدة (big-four) والمتخصصة، بما فيها مسودات arXiv، وأوراق CCS/S&P/USENIX/NDSS السابقة، والإفصاحات المتزامنة، وسجلات CVE والتحذيرات، وسلالة الهجوم والدفاع التي تتوقع لجنة برامج SIGSAC أن تُنسب إليها."
description_zh: "把 ACM CCS 投稿放进安全四大会议与专门文献的脉络中：梳理 arXiv 预印本、CCS/S&P/USENIX/NDSS 前作、同期披露、CVE 与安全公告，并厘清攻防谱系与新颖性边界，避免与该会议期刊的重复投稿规则冲突。"
examples_zh:
  - "帮我把这篇 CCS 稿子的相关工作补上 S&P 和 USENIX Security 的攻防线"
  - "审稿人说我漏了同期披露和 CVE，相关工作该怎么改？"
examples_ar:
  - "استخدم الأعمال ذات الصلة في CCS لهذه المهمة"
  - "ساعدني في تطبيق الأعمال ذات الصلة في CCS على مشروعي الحالي"
---

# CCS Related Work

Use this to audit novelty and eligibility. Reopen the current CFP for dual-submission,
anonymity, and prior-publication rules before advising authors.

## Positioning checks

- Separate a genuine security advance from an engineering increment: a new attack class, a
  broken assumption, a defense with a new guarantee, or a measurement that overturns received
  wisdom.
- Compare against all four top venues, not just CCS. A SIGSAC PC expects the nearest attack
  or defense from S&P, USENIX Security, and NDSS to be cited and distinguished.
- Credit the practitioner and disclosure record: relevant CVEs, vendor advisories, and public
  exploit write-ups count as prior art at CCS even when they are not peer-reviewed papers.
- Cite arXiv and preprint versions without breaking double-blind review; do not point
  reviewers to identity-revealing pages or your own advisory.
- Explain overlap with any concurrent disclosure and do not submit duplicate archival work.
- Use related work to sharpen the delta: a stronger attacker, a weaker assumption, a lower
  overhead, a wider measurement, or a defense where prior work had only detection.

## Literature-lane table

| Literature lane | Typical sources | What CCS reviewers check |
|---|---|---|
| Security big four | CCS, IEEE S&P, USENIX Security, NDSS proceedings | Whether the nearest attack/defense is compared or explicitly distinguished |
| Specialist venues | PETS/PoPETs, ESORICS, ACSAC, CRYPTO/EUROCRYPT | Whether the sub-community's known results are acknowledged |
| Practitioner record | CVEs, vendor advisories, CTF and exploit write-ups | Whether a known real-world case predates the claimed novelty |

A bibliography citing only academic papers while ignoring a well-known CVE that already
demonstrated the attack is a recognizable CCS reject pattern that no amount of measurement
polish repairs.

## Positioning vignette

Imagine the paper reports a new cache side-channel that recovers keys from a TLS library. Its
nearest neighbors: an S&P paper with a slower channel, a USENIX defense that assumed the
channel was impractical, and a public CVE for a related timing bug. The novelty sentence
should name all three contrasts — a faster channel than the S&P line, a break of the USENIX
paper's practicality assumption, and a distinct root cause from the CVE.

## Concurrent-work judgment calls

- Independently concurrent arXiv or disclosure work: cite neutrally, state the technical
  difference, and avoid priority claims reviewers cannot verify.
- Your own prior workshop or poster version: usually citable and non-archival, but verify
  against the current CFP wording and phrase the citation to preserve double-blind review.
- When unsure whether a co-located CCS workshop counts as archival overlap, declare it in the
  submission form rather than gambling on a chair's reading.

## Output format

```text
[Eligibility] clear / needs declaration / risky
[Closest literatures] <big-four / specialist / practitioner record>
[Nearest 3 works] <work -> distinction>
[Archival-overlap risk] <none / issues>
[Novelty sentence] <CCS-ready contribution contrast>
```
