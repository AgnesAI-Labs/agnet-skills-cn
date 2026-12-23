---
name: "acl-artifact-evaluation"
name_ar: "تقييم مخرجات ACL"
description: >-
  Use when packaging code, datasets, prompts, model outputs, or annotation materials for an ACL submission under ACL Rolling Review, covering anonymized supplement archives, scientific-artifact items of the Responsible NLP checklist, licensing and intended-use documentation, data statements, and post-acceptance public release.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - acl
  - artifact
  - evaluation
examples:
  - Use acl artifact evaluation for this task
  - Help me apply acl artifact evaluation to my current project
name_zh: "ACL 产物评估"
description_ar: "يُستخدم عند تغليف الشيفرة أو مجموعات البيانات أو المطالبات (prompts) أو مخرجات النماذج أو مواد التعليق التوضيحي لتقديم إلى ACL ضمن ACL Rolling Review، ويغطي أرشيفات الملاحق المجهولة، وعناصر المخرجات العلمية في قائمة Responsible NLP، وتوثيق التراخيص والاستخدام المقصود، وبيانات البيانات (data statements)، والإصدار العام بعد القبول."
description_zh: "为 ACL Rolling Review 稿件打包代码、数据、提示词、模型输出或标注材料：整理匿名补充归档、Responsible NLP 清单的科研制品条目、许可说明及数据声明，并规划录用后公开。ACL 无单独 artifact badge，制品审查并入补充材料与清单评审。"
examples_zh:
  - "投 ARR 时我的代码和数据集要怎么匿名打包，Responsible NLP 清单 B 节怎么填？"
  - "帮我给这篇 ACL 论文补数据声明和许可说明，规划录用后的公开发布"
examples_ar:
  - "استخدم تقييم مخرجات ACL لهذه المهمة"
  - "ساعدني في تطبيق تقييم مخرجات ACL على مشروعي الحالي"
---

# ACL Artifact Evaluation

Use this to plan the evidence package around an ACL paper. ACL has no separate
artifact-badge track; instead, artifact scrutiny is folded into review through
the supplement archive and Section B ("scientific artifacts") of the
Responsible NLP checklist, which reviewers cross-check against the PDF.

## What counts as an artifact here

- Code: training/inference scripts, evaluation harnesses, prompt templates.
- Data: new corpora, annotations, filtered subsets of existing corpora, test
  suites, adversarial sets.
- Model outputs: generations, ranked lists, logits used in analysis — often the
  cheapest way to make an LLM paper checkable without GPUs.
- Human-subject materials: annotation guidelines, interface screenshots,
  consent text, compensation description.

## Submission-time packaging rules

- Supplements upload as .tgz/.zip through the OpenReview form; links to
  tracked cloud storage are not acceptable, and any linked page must be
  anonymous.
- Scrub identity everywhere reviewers can look: file paths, git metadata,
  notebook author fields, license headers, dataset hosting pages, README
  contact lines.
- Reviewers are not required to open supplements. The paper plus checklist
  must stand alone; the archive is for verification, not for essential content.

## Checklist items your artifact must satisfy

| Responsible NLP item (Section B) | Artifact implication |
|---|---|
| Cited creators + versions of used artifacts | Pin dataset/model versions in the README and bibliography |
| License / terms of use stated | Include the license you release under *and* those you consumed under |
| Use consistent with intended use | Justify research use of scraped or user-generated data |
| PII and offensive content handled | Describe scanning/anonymization steps actually performed |
| Documentation of domains, languages, demographics | Ship a data statement or datasheet, not just row counts |
| Statistics on splits reported | Train/dev/test sizes in both paper and README |

Checklist answers contradicted by the archive read as misleading information —
grounds for desk rejection under ARR policy, and a credibility wound even when
not enforced.

## What an ACL reviewer opens first

1. The README — it has roughly one minute to orient them.
2. Prompt files and evaluation scripts, for any LLM claim: exact prompts,
   decoding parameters, and scoring code are the reproduction spine.
3. Annotation guidelines, for any dataset or human-eval claim: reviewers judge
   whether the labels could possibly mean what the paper says.
4. A sample of the data itself — quality problems visible in twenty random
   examples have sunk otherwise strong resource papers.

## Vignette: packaging a multilingual benchmark submission

A hypothetical paper releases a 7-language reading-comprehension test suite
built from news text plus a baseline evaluation of five LLMs.

- Ship per-language provenance: source, license, collection window, and the
  filtering pipeline as runnable code, since "web text" alone fails checklist
  item B on documentation.
- Include annotator guidelines, pay, recruitment channel, and agreement
  statistics; multilingual annotation quality is the first attack surface.
- Provide the exact prompts and outputs for all five models so reviewers can
  re-score without API keys.
- Keep a versioned, hash-stamped test file so post-publication contamination
  can be audited later.

## Release ladder after acceptance

```text
anonymous supplement  ->  public repo + dataset page  ->  archived, versioned release
   (review-time)          (camera-ready links)            (DOI/hub artifact, cited version)
```

Post-acceptance, register the artifact where your community actually looks
(model/dataset hubs, a maintained repo), state the license explicitly, and put
the citation-of-record (the Anthology entry) in the README.

## Anonymization sweep, concretely

Run these before zipping, on a copy:

```bash
# authorship trails in code and docs
grep -ri "yourname\|yourlab\|university" . --include="*.py" --include="*.md"
# git history and remotes leak owners
rm -rf .git; # or re-init a fresh repo for the archive copy
# notebook metadata carries usernames and kernel paths
jupyter nbconvert --clear-output --inplace *.ipynb
# absolute paths in configs and logs
grep -r "/home/\|/Users/" . | head
```

Then check the parts tools miss: license headers naming the lab, dataset
hosting pages with institutional branding, model cards listing maintainers,
and README badges pointing at owner-named CI.

## Sizing and format sanity

- Keep the archive lean: strip checkpoints reviewers cannot load anyway,
  cached datasets, and virtualenvs; describe big assets and provide them at
  camera-ready instead.
- One top-level README, one environment file, one entry point per claimed
  result — reviewers grant roughly a minute before giving up.
- Verify the .zip/.tgz opens on a machine that has never seen the project;
  OpenReview upload limits and accepted fields vary by cycle, so check the
  live form rather than last cycle's.

## Output format

```text
[Artifact role] anonymous supplement / camera-ready release / public benchmark
[Contents] <code/data/prompts/outputs/guidelines>
[Checklist alignment] <Section B items satisfied vs missing>
[Anonymity findings] <paths/metadata/hosting leaks>
[Release plan] <post-acceptance registry, license, versioning>
```
