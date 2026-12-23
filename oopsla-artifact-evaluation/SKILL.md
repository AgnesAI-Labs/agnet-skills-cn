---
name: "oopsla-artifact-evaluation"
name_ar: "تقييم مخرجات OOPSLA"
description: >-
  Use when packaging an artifact for an accepted OOPSLA paper under the SPLASH artifact-evaluation track — surviving the kick-the-tires phase, earning the Functional and Reusable badges, depositing a Zenodo snapshot with a DOI for Available, and aligning artifact claims with the paper's Data-Availability Statement.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - oopsla
  - artifact
  - evaluation
examples:
  - Use oopsla artifact evaluation for this task
  - Help me apply oopsla artifact evaluation to my current project
name_zh: "OOPSLA 产物评估"
description_ar: "استخدمه عند تجهيز مادة أثرية لورقة OOPSLA مقبولة ضمن مسار تقييم المخرجات في SPLASH — اجتياز مرحلة kick-the-tires، والحصول على شارات Functional وReusable، وإيداع لقطة Zenodo مع DOI لشارة Available، ومواءمة مزاعم المادة الأثرية مع بيان توفر البيانات في الورقة."
description_zh: "已录用或小修的 OOPSLA 论文如何做 SPLASH 产物评估：通过 kick-the-tires 阶段，争取 Functional 与 Reusable 徽章，在 Zenodo 存入带 DOI 的快照以拿 Available，并让产物声明与论文的数据可用性声明一致。覆盖两轮截止和单盲评审要求。"
examples_zh:
  - "我的 OOPSLA 论文录用了，artifact 怎么准备才能拿到 Functional 和 Reusable？"
  - "OOPSLA 产物评估的 kick-the-tires 和 Zenodo DOI 快照该怎么安排？"
examples_ar:
  - "استخدم تقييم مخرجات OOPSLA لهذه المهمة"
  - "ساعدني في تطبيق تقييم مخرجات OOPSLA على مشروعي الحالي"
---

# OOPSLA Artifact Evaluation

SPLASH runs a unified artifact-evaluation track for its research papers,
open only to **Accepted and Minor Revision** OOPSLA papers; the 2027 edition
uses a **two-phase** process — an opening *kick-the-tires* pass where
evaluators check the artifact builds and starts at all (Round 1: February
1–7, 2027), then the full evaluation — awarding **Artifact Evaluated:
Functional** (documented, consistent, complete, exercisable) or **Reusable**
(Functional plus organization and documentation that support reuse),
**Results Reproduced** (the AEC can replicate the paper's main claims), and
**Available** (a DOI-archived snapshot, e.g. on Zenodo; publisher-controlled
and strongly encouraged for every passing artifact absent licensing or
privacy constraints). Artifacts are submitted as a stable DOI URL; review is
single-blind. 2027 artifact deadlines: January 26, 2027 (Round 1) and August
3, 2027 (Round 2); notifications March 9 and September 15, 2027.

## Design for the kick-the-tires failure mode

Most artifacts that miss a badge die in the first hour of a stranger's time:
a build that assumes your machine. The discipline is to treat the evaluator
as a hostile fresh VM.

```text
Golden-path contract (put this at the top of README.md):
  1. Requirements: OS/arch, RAM, disk, expected wall-clock time
  2. One command to build (container image or pinned toolchain)
  3. One command for a 10-minute smoke result mapped to a named claim
  4. One command per paper table/figure, each with expected output range
  5. What may legitimately differ on other hardware, and by how much
```

Dry-run the contract yourself on a machine that has never seen the project —
laptop-hosted paths, private registries, and license-gated dependencies are
the classic silent breakers.

## Badge strategy

| Badge | What actually earns it | Cheap mistakes that forfeit it |
| --- | --- | --- |
| Functional | Inventory + docs sufficient to exercise the artifact; results consistent with the paper | Missing inputs; undocumented flags; claims that need hardware you didn't disclose |
| Reusable | Clear structure, extension points, explained internals — a stranger could build *on* it | A working but opaque tarball; hard-coded paths; no guidance beyond replication |
| Available | Zenodo (or equivalent archival) deposit with DOI | GitHub-only "archive" (mutable, not archival); DOI minted after the camera-ready statement was frozen |

Reusable is where OOPSLA-style artifacts differentiate: language
implementations, calculi mechanizations, and corpus studies are exactly the
artifacts other groups extend, so structure the repository as a tool, not as
a paper appendix.

## Claim-to-artifact mapping

Evaluators read the paper's claims against what the artifact demonstrates.
Build the mapping explicitly and reuse it in three places: the artifact
README, the evaluation submission form, and the paper's Data-Availability
Statement (`oopsla-submission` requires the statement; `oopsla-camera-ready`
updates it with the final DOI).

- Every quantitative table/figure → a script that regenerates it.
- Every qualitative claim ("scales to", "handles all of") → a named test or
  corpus directory that witnesses it.
- Every claim the artifact *cannot* support (proprietary benchmark, cluster
  scale) → an explicit exclusion with justification, declared up front rather
  than discovered by the evaluator.

## Scope and timing notes

- Artifact evaluation is tied to acceptance rounds; papers accepted in Round 1
  and Round 2 flow through the process in different windows — read the track
  page for the round you were accepted in.
- Zenodo deposits are versioned: mint the DOI early, then publish updated
  versions as evaluation feedback lands; the DOI in the published article
  should resolve to the final version.
- Anonymity is over at this stage, but the *paper's* review-time supplement
  and the artifact must not contradict each other (`oopsla-supplementary`).

## Output format

```text
[Phase readiness] kick-the-tires dry-run: pass / failures listed
[Badge targets] Functional / +Reusable / +Available, with gaps per badge
[Claim map] <n claims mapped / m unmapped — list unmapped>
[Deposit] Zenodo DOI status + version plan
[Statement sync] Data-Availability Statement consistent: yes/no
```
