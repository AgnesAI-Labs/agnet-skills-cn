---
name: "network-and-distributed-system-security-symposium"
name_ar: "NDSS"
description: >-
  Use when targeting Network and Distributed System Security Symposium (NDSS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for security flagship.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - network
  - distributed
  - system
  - security
  - symposium
examples:
  - Use network and distributed system security symposium for this task
  - Help me apply network and distributed system security symposium to my current project
name_zh: "NDSS 会议匹配"
description_ar: "استخدمه عند استهداف Network and Distributed System Security Symposium (NDSS) أو تقرير ما إذا كانت مخطوطة علوم حاسوب تناسب هذه المنصة. يشفّر ملاءمة المؤتمر، والتأطير، ومعيار الأدلة، وفحوص دورة التقديم، وموقف الرد، ومخاطر الرفض المكتبي لمنصة الأمان الرائدة."
description_zh: "网络安全、分布式系统安全、Web 安全、隐私与应用密码学方向的稿件能否投 NDSS？该会看重贴近现实的攻击者模型与严谨实验验证；技能评估会议契合度、贡献框定、证据门槛和投稿周期，也提示审稿回复姿态与直接拒稿风险。"
examples_zh:
  - "这篇关于分布式系统隐私保护的论文适合投 NDSS 吗？"
  - "按 NDSS 的评审口味，我的攻击者模型和实验验证还缺什么？"
examples_ar:
  - "استخدم NDSS لهذه المهمة"
  - "ساعدني في تطبيق NDSS على مشروعي الحالي"
---

# Network and Distributed System Security Symposium (NDSS)

## Conference positioning

Network and Distributed System Security Symposium (NDSS) is a top computer-science conference venue for network security, distributed systems security, web security, privacy, and applied cryptography. It rewards a networked-security paper with realistic attacker model and careful experimental validation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names NDSS / Network and Distributed System Security Symposium as the target venue.
- A manuscript in network security needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: network security, distributed systems security, web security, privacy, and applied cryptography.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to NDSS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as adversarial-method reviewers. Threat model, ethics, disclosure, adaptive attacks, and reproducible evidence are central.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: network security, distributed systems security, web security, privacy, and applied cryptography.
- Distinctive fingerprint for reviewer calibration: network, security, distributed, privacy, applied, cryptography, venue-specific, contribution, flagship, ndss-symposium.
- Official anchor domain: www.ndss-symposium.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in security
  flagship and the author can say why NDSS reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `usenix-security-symposium` (USENIX
  Security), `acm-conference-on-computer-and-communications-security` (CCS), `privacy-
  enhancing-technologies-symposium` (PETS), `annual-computer-security-applications-conference`
  (ACSAC). Break ties by contribution type, evidence shape, reviewer community, and the
  current official CFP from www.ndss-symposium.org.

## NDSS-specific routing detail

- Prefer NDSS when the security contribution is anchored in networked, distributed, web, protocol, privacy, or applied-cryptography settings and the threat model is realistic enough for Internet-deployed systems.
- Use USENIX Security as the closest contrast: USENIX often rewards broader systems-security artifacts and measurement depth, while NDSS is especially natural for network/protocol security, responsible disclosure, deployment realism, and web-scale adversary models.
- Route to PETS when privacy is the primary lens, CCS or IEEE S&P for broader security-theory/system balance, IMC/SIGCOMM for networking measurement, and ACSAC for applied operational security when the novelty bar is more practitioner-facing.

## Method & evidence bar

- Define the threat model, attacker capabilities, disclosure posture, and ethics review before presenting results.
- Use realistic targets, baselines, and measurement methodology; avoid sensational claims unsupported by evidence.
- For defenses, evaluate adaptive attacks and deployment costs; for attacks, document responsible handling.
- For NDSS, the evidence must support the venue-specific signature: a networked-security paper with realistic attacker model and careful experimental validation.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Make the security claim precise: vulnerability class, adversary model, defense guarantee, or measurement finding.
- Explain impact without overstating exploitability beyond the tested conditions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Open the live official venue page: https://www.ndss-symposium.org/
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: the current security-conference CFP, ethics/disclosure policy, artifact policy, and submission system.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at NDSS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle security flagship papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving NDSS reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses NDSS's bar, compare against `ieee-symposium-on-security-and-privacy` / `usenix-security-symposium` / `acm-conference-on-computer-and-communications-security` / `privacy-enhancing-technologies-symposium`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Network and Distributed System Security Symposium (NDSS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
