---
name: "icalp-experiments"
name_ar: "حجج ICALP الحسابية"
description: >-
  Use when matching the argument of an ICALP (EATCS) theory paper to its claim — choosing the proof strategy for an upper or lower bound, deciding when supporting computation (SAT/SMT-verified base cases, computer-assisted case analysis, exhaustive small-case checks) legitimately backs a theorem, and keeping any such computation reproducible without turning a proof paper into an experimental one.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - icalp
  - experiments
examples:
  - Use icalp experiments for this task
  - Help me apply icalp experiments to my current project
name_zh: "ICALP 实验设计"
description_ar: "استخدمه عند مطابقة حجة ورقة نظرية في ICALP (EATCS) مع ادعائها — اختيار استراتيجية الإثبات لحد أدنى أو أعلى، وتحديد متى يدعم الحساب (حالات أساس متحقق منها بـ SAT/SMT، أو تحليل حالات بمساعدة الحاسوب، أو فحوص استنفاد للحالات الصغيرة) نظرية بشكل مشروع، وإبقاء أي حساب كهذا قابلًا للتكرار دون تحويل ورقة إثبات إلى ورقة تجريبية."
description_zh: "处理 ICALP 理论论文中论证与论断的匹配：为上界或下界选择证明策略，判断哪些辅助计算（SAT/SMT 验证的基例、计算机辅助分类、小规模穷举）能合法支撑定理，并保持其可复现而不把证明论文写成实验论文。"
examples_zh:
  - "我这篇 ICALP 论文的下界证明卡住了，该用归约还是对手论证，帮我梳理证明策略"
  - "我想用程序穷举验证小规模基例来支撑定理，ICALP 审稿人会接受这种计算吗？"
examples_ar:
  - "استخدم حجج ICALP الحسابية لهذه المهمة"
  - "ساعدني في تطبيق حجج ICALP الحسابية على مشروعي الحالي"
---

# ICALP Experiments (proof strategy, and computation in service of proofs)

At ICALP there is usually **no experiment section** — the evidence for the claim *is the proof*. This
skill is therefore about matching the **argument** to the **claim shape**, and about the narrow, real
cases where **computation supports a theorem** (a computer-assisted proof, an SMT-checked base case, an
exhaustive small-case verification). It is deliberately not an empirical-evaluation guide: a paper
whose contribution is a benchmark result is mis-routed (`icalp-topic-selection`).

## Match the argument to the claim

| Claim shape | The argument that fits | Common failure caught by referees |
|---|---|---|
| Upper bound / faster algorithm | Algorithm + correctness proof + complexity analysis | Correctness hand-waved; complexity ignores a hidden cost |
| Approximation ratio | An analysis bounding cost vs optimum, with a tight example | Ratio proved only on the easy case; no tight instance |
| Lower bound (unconditional) | A reduction, adversary, or information-theoretic argument | Model too weak to be interesting, or gap left open |
| Conditional lower bound | A fine-grained reduction from SETH/3SUM/APSP | Wrong assumption invoked; reduction loses a factor |
| Decidability / complexity (Track B) | A decision procedure + matching hardness | Procedure sketched; hardness for a different fragment |
| Dichotomy / characterization | Exhaustive case analysis with each case proved | A case silently dropped; "similarly" hiding a hard case |

## When computation legitimately supports a theorem

Some ICALP results genuinely rely on computation. It must be **rigorous and checkable**, not
suggestive:

- **Exhaustive small-case verification** — checking a property for all objects up to size *k* as a base
  case of an induction. State the exact range, the encoding, and make the search reproducible.
- **SAT/SMT-certified steps** — using a solver to verify a finite gadget or unsatisfiability. Ship the
  encoding and, where possible, an independently checkable **certificate** (UNSAT proof, Farkas
  witness), not just "the solver said so."
- **Computer-assisted case analysis** — a program enumerating cases in a proof. The program is part of
  the proof; its logic must be described and its output verifiable.

The bar: a referee (or a reader of the full version) must be able to **re-run or independently check**
the computation. A number a solver produced with no reproducible input is not a proof step.

## Keep it a proof paper, not an experiment paper

- Supporting computation **certifies a step**; it does not *replace* the theorem. If the only evidence
  for the main claim is "it worked on our instances," the paper is experimental and belongs elsewhere.
- Do **not** add a benchmark table to a theory paper to look more complete — ICALP referees read it as
  either irrelevant or as a signal the theorem is weak.
- Running time *measured* is not running time *proved*. The contribution is the provable bound.

## Reproducibility of the computational part

If computation backs a proof, treat it like the full version (see `icalp-reproducibility`):

- Provide the **code and inputs** (or precise pseudocode) in the appendix / full version or a public
  repository referenced at camera-ready.
- Provide **certificates** an independent checker can verify where the technique allows.
- Pin versions (solver, seed if randomized search) so the check is deterministic.

## Worked vignette: a dichotomy with a computer-checked base

A Track B paper proves a dichotomy over a family of constraint languages: tractable vs NP-hard. The
inductive step is by hand; the base cases (finitely many small languages) are verified by an exhaustive
program. To meet the bar: state the finite base set precisely, describe the enumeration, ship the code
and its output in the full version, and — for the hardness base cases — include reductions a referee can
check by hand rather than leaving them to the program alone. State clearly which cases are
machine-verified and which are proved analytically.

## Output format

```text
[Claim shape] upper / approximation / lower (uncond) / lower (conditional) / decidability / dichotomy
[Argument fit] the proof strategy matches the claim? gaps: <where>
[Computation role] none / base-case check / solver-certified step / computer-assisted cases
[Checkability] certificate or reproducible input provided? independent check possible? yes/no
[Not-an-experiment guard] is the theorem the evidence (not benchmark performance)? yes/no
[Fix queue] <ordered: proof gaps, missing certificates, mis-routed empirical framing>
```
