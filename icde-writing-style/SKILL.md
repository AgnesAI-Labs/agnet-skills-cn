---
name: "icde-writing-style"
name_ar: "أسلوب كتابة ICDE"
description: >-
  Use when revising an IEEE ICDE paper for the first-page data-engineering contract, a reconstructable mechanism description, the running-example device, performance claims scoped to the workloads actually run, single-blind first-person phrasing, and 12-page IEEE two-column compression that survives a builder-heavy program committee.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icde
  - style
examples:
  - Use icde writing style for this task
  - Help me apply icde writing style to my current project
name_zh: "ICDE 写作规范"
description_ar: "استخدمه عند مراجعة ورقة IEEE ICDE للعقد الصفحة الأولى لهندسة البيانات، ووصف آليات قابل لإعادة البناء، وأداة المثال الجاري، وادعاءات الأداء محصورة بأحمال العمل التي شُغّلت فعلًا، وصياغة المتكلم الأحادية التعمية، وضغط IEEE ذي العمودين في 12 صفحة الذي يصمد أمام لجنة برنامج كثيفة البنّائين."
description_zh: "按 IEEE ICDE 的写作要求修改论文：首页交代数据工程契约，把机理写到可复现的程度，使用贯穿全文的示例，把性能声明限定在实际测过的工作负载上，用单盲允许的第一人称措辞，并在 IEEE 双栏 12 页内让偏重系统实现的审稿委员会信服。"
examples_zh:
  - "帮我把 ICDE 论文的引言改成第一页就说清瓶颈、机理和实测证据"
  - "ICDE 正文只有 12 页，我的相关工作和实验该怎么压缩"
examples_ar:
  - "استخدم أسلوب كتابة ICDE لهذه المهمة"
  - "ساعدني في تطبيق أسلوب كتابة ICDE على مشروعي الحالي"
---

# ICDE Writing Style

Use this when revising the main paper. ICDE papers must state, compactly, what
data-engineering primitive is new and give a builder enough to reconstruct it, all inside a
tight IEEE two-column budget.

## Revision rules

- Put the **data-engineering contribution on the first page**: the bottleneck, why current
  systems fall short, the mechanism, the measured evidence, and who can build on it.
- Name the **bottleneck and the operating point**. A systems claim without a workload,
  hardware, and cost metric is unfalsifiable and reads as marketing to an ICDE reviewer.
- Make the **mechanism reconstructable**. The reader should be able to rebuild the core idea
  from the body; "a novel structure" is not a mechanism.
- Pair every performance claim with a **figure, table, or measured crossover**, and disclose
  the **cost** of every gain — ICDE reviewers distrust a win with no accounting.
- Use a **running example** (one concrete workload) introduced early and reused; it carries
  intuition through the paper more efficiently than repeated abstraction.
- Because ICDE is **single-blind**, write in natural first person and cite your own prior work
  directly — do not perform the anonymity contortions a double-blind venue requires.

## Mechanism-presentation discipline

- State the **one idea** in a single sentence before the details ("move ordering off the write
  path"). Everything else is elaboration.
- Give the algorithm as pseudocode or a labeled figure, then walk it on the running example;
  builders read the walk, not the prose.
- Keep **problem-dependent costs visible** — write amplification, memory overhead, tail
  latency; silently omitting the cost of a mechanism is a standing ICDE complaint.
- Define notation and system parameters once, in one place; two-column pages punish redundant
  redefinition.
- Separate **what is measured** from **what is argued**; label conjecture as conjecture.

## Sentence-level rewrites

| Draft pattern | ICDE-safe rewrite |
|---|---|
| "Our system is much faster..." | "sustains 1.2M inserts/s where the LSM baseline stalls above 0.9M (Fig. 4)" |
| "Under realistic workloads..." | "On the fleet-telemetry trace and a swept append-to-scan generator..." |
| "A novel index structure..." | "A two-tier index that defers ordering to read time" |
| "Achieves state-of-the-art..." | Claim scoped to the workloads and hardware actually tested |
| "With negligible overhead..." | "at a memory cost of X and a median read-latency factor of Y (Table 3)" |

## Vignette: compressing into 12 IEEE two-column pages

A draft with a full protocol, six figures, and a sprawling related-work section: keep the
mechanism, the pseudocode, the two decision-critical figures (the throughput plot and the
cost/crossover plot), and the ablation that isolates the mechanism. Compress related work into
contrast sentences, and move secondary sweeps, full trace documentation, and extra baselines to
the supplement with explicit forward references. The test of a good cut: a reviewer can
reconstruct the system and believe the headline number without opening the supplement.

## Output format

```text
[Writing diagnosis] clear / under-specified / overclaimed / overloaded
[First-page fix] <new framing: bottleneck -> mechanism -> evidence>
[Claim discipline] <claim -> figure/table/crossover, with cost disclosed>
[Mechanism clarity] <is the one idea reconstructable? gap if not>
[Compression cuts] <move / delete / merge to fit 12 pages>
```
