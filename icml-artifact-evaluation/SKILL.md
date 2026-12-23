---
name: "icml-artifact-evaluation"
name_ar: "تقييم مواد ICML"
description: >-
  Use when packaging ICML artifacts - code, data, model weights, simulators, benchmarks, proof scripts, notebooks, anonymous repositories, and supplementary code/data ZIPs - for both the double-blind review package and the public release that accompanies accepted PMLR papers. Use when checking anonymity, decision relevance, licensing, and the OpenReview code URL field under current ICML rules.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icml
  - artifact
  - evaluation
examples:
  - Use icml artifact evaluation for this task
  - Help me apply icml artifact evaluation to my current project
name_zh: "ICML 产物评估"
description_ar: "استخدمه عند تعبئة مواد ICML - الكود والبيانات وأوزان النماذج والمحاكيات والمعايير ونصوص الإثبات والدفاتر ومستودعات مجهولة وملفات ZIP التكميلية للكود/البيانات - لحزمة المراجعة مزدوجة التعمية والإصدار العام المرافق لأوراق PMLR المقبولة. استخدمه عند فحص التعمية وملاءمة القرار والترخيص وحقل URL الكود في OpenReview وفق قواعد ICML الحالية."
description_zh: "打包 ICML 产物——代码、数据、模型权重、模拟器、基准、证明脚本、笔记本、匿名仓库和补充代码 ZIP——兼顾双盲评审包与录用后随 PMLR 论文的公开释出，检查匿名性、决策相关性、许可证以及当前规则下 OpenReview 的代码 URL 字段。"
examples_zh:
  - "帮我给 ICML 的匿名代码仓库做匿名检查，清理提交记录和本地路径"
  - "ICML 录用了，OpenReview 的代码 URL 和 PMLR 公开产物该怎么发布"
examples_ar:
  - "استخدم تقييم مواد ICML لهذه المهمة"
  - "ساعدني في تطبيق تقييم مواد ICML على مشروعي الحالي"
---

# ICML Artifact Evaluation

ICML does not let artifacts sit outside the paper's scientific argument. Reproducibility and code
availability are explicitly considered in decision-making, and accepted submissions may publish the
original supplementary material on OpenReview.

## Review-stage package

- Decide whether the artifact is code, data, model weights, simulator, benchmark, proof script,
  notebook, or supplementary manuscript.
- Anonymize authors, repository ownership, filenames, commit history, logs, model cards, dataset
  cards, licenses, and personal paths.
- If using an anonymous repository, put it on a branch that will not change after the submission
  deadline.
- Put critical evaluation material in the paper body, not only in supplement. Reviewers decide
  whether to consult appendices or supplementary material.
- Provide minimal commands, environment details, expected runtime, hardware assumptions, and result
  mapping.

## Public-release package

- Because accepted original supplementary material may become public, review-stage artifacts should
  not contain private, illegal, or unreleasable content.
- For camera-ready, final supplementary material is not uploaded separately; code/data should move
  to a public repository or archive and be linked in the paper/OpenReview code URL field.
- Add clear licenses and persistent identifiers when possible.

## Anonymity leak checklist

ICML double-blind review means a single deanonymizing artifact can trigger a desk reject, so audit
the package the way an adversarial reviewer would.

| Leak vector | Where it hides | Mitigation |
| --- | --- | --- |
| Repo ownership | Anonymous-repo account name, commit author | Use a fresh anonymized host, strip git history |
| File metadata | PDF author field, notebook kernel, model card | Clear metadata, rename author paths |
| Hard-coded paths | Cluster usernames in scripts and logs | Replace with placeholders before zipping |
| External links | Personal site, non-anonymous URL, shortener | Remove or route through an anonymous mirror |

## Worked vignette: optimizer artifact package

A paper shipping an adaptive optimizer includes training scripts, a pretrained checkpoint, and a
proof-checking notebook. The review package gives minimal commands, expected runtime, and the
hardware assumption so a reviewer can map a command to a benchmark number, while the checkpoint
filename and the notebook kernel are scrubbed of the lab name. Because accepted ICML supplements can
become public, the team confirms the checkpoint is releasable and the license is stated before the
deadline, then plans the public repository and OpenReview code URL for camera-ready.

## Output format

```text
[Artifact role] code / data / model / benchmark / proof / none
[Review package] sufficient / incomplete / unsafe
[Anonymity risks] <metadata, repo, filenames, links>
[Decision relevance] <why reviewers need it>
[Public release plan] <repo/archive/license/code URL>
```

