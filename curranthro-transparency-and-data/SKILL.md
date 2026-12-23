---
name: "curranthro-transparency-and-data"
name_ar: "شفافية وبيانات Current Anthropology"
description: >-
  Use when handling research ethics, consent, community accountability, and data/transparency for a Current Anthropology (CA) manuscript — informed consent, anonymization, protection of vulnerable interlocutors, heritage and repatriation obligations, and what (and what NOT) to share, plus the Wenner-Gren copyright assignment. At CA this is an ethics-and-accountability skill; protecting people can override sharing data. Plans the ethics and transparency; it does not grant waivers.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - curranthro
  - transparency
  - data
examples:
  - Use curranthro transparency and data for this task
  - Help me apply curranthro transparency and data to my current project
name_zh: "《Current Anthropology》伦理与数据透明"
description_ar: "استخدمه عند معالجة أخلاقيات البحث والموافقة والمساءلة المجتمعية والبيانات/الشفافية لمخطوطة Current Anthropology (CA) — الموافقة المستنيرة، وإخفاء الهوية، وحماية المحاورين المستضعفين، والتزامات التراث والاستعادة، وما يجب (وما لا يجب) مشاركته، بالإضافة إلى تنازل حقوق النشر لـ Wenner-Gren. في CA هذه مهارة أخلاقيات ومساءلة؛ حماية الناس قد تتجاوز مشاركة البيانات. يخطط الأخلاقيات والشفافية؛ ولا يمنح إعفاءات."
description_zh: "处理 Current Anthropology 稿件的伦理、同意、社区问责与数据透明：知情同意、匿名化、保护脆弱受访者、遗产与归还义务、哪些数据该共享哪些绝不该共享，以及 Wenner-Gren 基金会的版权转让。在 CA，保护人可以优先于共享数据，伦理问题会在公开评论中暴露。"
examples_zh:
  - "我的 Current Anthropology 稿件涉及脆弱群体访谈，哪些数据和材料不能共享？"
  - "帮我检查 CA 稿件的知情同意、匿名化和遗产授权是否写清楚"
examples_ar:
  - "استخدم شفافية وبيانات Current Anthropology لهذه المهمة"
  - "ساعدني في تطبيق شفافية وبيانات Current Anthropology على مشروعي الحالي"
---

# Ethics, Consent & Accountability (curranthro-transparency-and-data)

At CA, "transparency" is not primarily a reproducibility package — it is **research ethics and
accountability** toward the people and communities anthropologists work with. The single most important
rule: **protecting people can override sharing data.** Because Major Articles receive the **CA✩
Treatment**, an unresolved ethics problem will be exposed to international, signed Comment — design
ethics in from the start (run this skill early *and* before submission). CA also requires **assignment of
copyright to the Wenner-Gren Foundation** for major articles, reports, forums, discussion items, and
commentaries — factor that into any data/material reuse plan.

## When to trigger

- Planning consent, anonymization, and accountability into a project (do this **early**)
- Working with vulnerable, criminalized, Indigenous, or displaced communities
- Handling human remains, sacred objects, genetic/biological samples, or cultural heritage
- Deciding what materials, transcripts, images, or data can — and cannot — be shared
- Preparing the manuscript's ethics statement and handling the Wenner-Gren copyright assignment

## Ethics core (anchor every decision here)

1. **Do no harm.** Anticipate harm to interlocutors and communities — reputational, legal, physical,
   cultural — and design to prevent it. When sharing would endanger people, **do not share**.
2. **Informed consent** is ongoing, not a one-time signature: people understand what participation and
   publication mean, and can withdraw. For media, consent covers *that* use of *that* image/recording.
3. **Be open and honest** about your role, funders, and purposes with those you study and with readers.
4. **Weigh competing obligations** transparently — to people studied, to scholarship, to communities,
   and to the discipline — and explain how you resolved conflicts.

## Anonymization & protection of interlocutors

- Anonymize people and often places (pseudonyms, composite or masked details) where exposure could cause
  harm; state your anonymization strategy and its limits.
- For **vulnerable or criminalized** communities, treat confidentiality as protective, not optional;
  consider not collecting or not retaining data that could be subpoenaed or leaked.
- Images: blur/withhold identifiers per consent; some images should not be published at all
  (see `curranthro-tables-figures`).

## Heritage, repatriation & biological materials

- **Cultural heritage & sacred objects:** respect community authority; some knowledge/objects should not
  be reproduced or published. Follow NAGPRA and relevant national/Indigenous protocols.
- **Human remains & repatriation:** document provenance and descendant-community consent; align with
  repatriation obligations; do not present ancestral remains as ungoverned data.
- **Genetic / biological data:** community consent (incl. group-level harms), benefit-sharing where
  appropriate; deposit only where consent and protocols permit.

## Data sharing & copyright (open-but-careful)

- Share what you ethically can (codebooks, non-sensitive materials, analysis details for quantitative
  subfields) and **document why** sensitive data are withheld, with an access/contact path where
  appropriate. Follow any UChicago Press / Editorial Manager data-availability prompt at upload.
- For biological/archaeological quantitative work, normal reproducibility hygiene applies: documented
  procedures, pinned versions, seeds — *subject to* the ethics constraints above. Sharing never trumps
  consent or community harm.
- **Wenner-Gren copyright:** CA requires assigning copyright to the Wenner-Gren Foundation for the main
  article types; ensure you hold the rights you assign (especially for co-held community materials,
  archival images, and others' media) before signing.

## Anti-patterns

- Treating ethics as IRB paperwork done once, not an ongoing relationship of care
- Publishing identifiable details/images that endanger interlocutors to look more transparent
- Reproducing sacred/heritage materials or ancestral remains against community wishes
- Extractive research: taking knowledge/samples with no consent, benefit, or accountability
- A "view from nowhere" that hides funders, role, or competing obligations
- Assigning Wenner-Gren copyright over materials you do not actually have the right to license

## Output format

```
【Ethics core】do-no-harm / consent / honesty / competing-obligations addressed? [Y/N]
【Consent】ongoing + covers publication & media use? [Y/N]
【Anonymization】strategy + limits stated; vulnerable interlocutors protected? [Y/N]
【Heritage/remains/biological】provenance + community authority + repatriation respected? [Y/N/NA]
【Data sharing】what is shared / what is ethically withheld + why
【Copyright】Wenner-Gren assignment rights confirmed for all included materials? [Y/N]
【Next】curranthro-review-process
```

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — CA ethics expectations, Wenner-Gren copyright assignment, data-availability prompts
- [`../../../shared-resources/empirical-methods/reporting-standards.md`](../../resources/shared/empirical-methods/reporting-standards.md) — background reporting hygiene for quantitative (biological/archaeological) subfields only
