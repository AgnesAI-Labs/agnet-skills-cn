---
name: "acm-international-symposium-on-high-performance-parallel-and-distributed-computing"
name_ar: "مؤتمر HPDC للحوسبة المتوازية"
description: >-
  Use when targeting ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for parallel/distributed computing.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - acm
  - international
  - symposium
  - high
  - performance
  - parallel
  - distributed
  - computing
examples:
  - Use acm international symposium on high performance parallel and distributed computing for this task
  - Help me apply acm international symposium on high performance parallel and distributed computing to my current project
name_zh: "ACM HPDC 会议匹配"
description_ar: "يُستخدم عند استهداف ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC) أو تقرير مدى ملاءمة مخطوطة علوم حاسوب لهذا المحفل. يضبط ملاءمة المؤتمر، والتأطير، وعتبة الأدلة، وفحوص دورة التقديم، وموقف الرد، ومخاطر الرفض السريع (desk-reject) للحوسبة المتوازية/الموزعة عالية الأداء."
description_zh: "并行与分布式计算、云与 HPC 系统、调度、工作流及数据密集型计算论文的 ACM HPDC 选会评估：强调真实分布式环境下的性能证据，并给出定位框架、投稿周期检查、审稿回复策略与桌拒风险。"
examples_zh:
  - "我这篇分布式调度系统论文适合投 HPDC 吗？"
  - "帮我按 HPDC 的要求补强这篇 HPC 工作流论文的扩展性和性能实验"
examples_ar:
  - "استخدم مؤتمر HPDC للحوسبة المتوازية لهذه المهمة"
  - "ساعدني في تطبيق مؤتمر HPDC للحوسبة المتوازية على مشروعي الحالي"
---

# ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC)

## Conference positioning

ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC) is a top computer-science conference venue for parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing. It rewards a distributed/HPC paper with performance evidence across realistic distributed settings. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names HPDC / ACM International Symposium on High-Performance Parallel and Distributed Computing as the target venue.
- A manuscript in parallel and distributed computing needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to HPDC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat HPDC as a parallel/distributed computing venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing.
- Distinctive fingerprint for reviewer calibration: parallel, distributed, computing, cloud, scheduling, workflows, data-intensive, venue-specific, contribution, hpdc.
- Official anchor domain: www.hpdc.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to HPDC when the contribution is parallel or distributed computing infrastructure,
  scheduling, runtime, resource management, or high-performance distributed systems.
- Compare SC for flagship HPC, PPoPP for parallel programming, SIGMETRICS for performance
  modeling, and systems venues when OS/networking is central.

## What distinguishes this venue from its closest siblings

- **What HPDC is.** The **ACM** International Symposium on **High-Performance Parallel and Distributed Computing** — HPC, distributed runtimes, and large-scale computing.
- **Real neighbors.** SC (Supercomputing), PPoPP, and ICS — not security venues.
- **Routing.** HPC/distributed-computing systems here; parallel-programming models to PPoPP.

## HPDC-specific routing detail

- Prefer HPDC when the core claim is about distributed/HPC execution, scheduling, workflows, cloud/HPC resource management, data-intensive computing, or runtime behavior at scale.
- Route wireless/mobile threat-model papers to WiSec, performance-modeling methodology to SIGMETRICS, and broad OS/network architecture to OSDI/NSDI/SIGCOMM when those communities own the main claim.
- HPDC evidence should show scale, workload realism, and resource tradeoffs across distributed settings, not just single-node benchmark gains.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; systems reviewers look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For HPDC, the evidence must support the venue-specific signature: a distributed/HPC paper with performance evidence across realistic distributed settings.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Open the live official venue page: https://www.hpdc.org/
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: the current USENIX/ACM/IEEE author kit, artifact policy, and submission system.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at HPDC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle parallel/distributed computing papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving HPDC reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses HPDC's bar, compare against `acm-symposium-on-operating-systems-principles` / `usenix-symposium-on-operating-systems-design-and-implementation` / `usenix-symposium-on-networked-systems-design-and-implementation` / `acm-sigcomm`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
