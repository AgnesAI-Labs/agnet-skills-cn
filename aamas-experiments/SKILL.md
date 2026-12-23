---
name: "aamas-experiments"
name_ar: "تجارب AAMAS"
description: >-
  Use when designing or auditing AAMAS experiments - self-play and population-based training, opponent selection, equilibrium and regret metrics, game-theoretic simulations, ablations, seeds, hyperparameters, compute, and claim-to-evidence fit - with emphasis on experiments that probe the interaction rather than chase a single-agent leaderboard.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - aamas
  - experiments
examples:
  - Use aamas experiments for this task
  - Help me apply aamas experiments to my current project
name_zh: "AAMAS 实验设计"
description_ar: "يُستخدم عند تصميم أو تدقيق تجارب AAMAS — اللعب الذاتي والتدريب القائم على السكان، واختيار الخصوم، ومقاييس التوازن والندم، والمحاكاة النظرية للألعاب، والاستئصال، والبذور، والمعاملات الفائقة، والحوسبة، وملاءمة الادعاءات بالأدلة — مع التركيز على التجارب التي تفحص التفاعل لا على ملاحقة لوحة صدارة وكيل واحد."
description_zh: "设计或审查 AAMAS 多智能体实验：自博弈与种群训练、对手选择、均衡与遗憾指标、博弈论仿真、消融、随机种子、超参数与算力，强调实验用来检验交互本身而不是刷单智能体榜单。"
examples_zh:
  - "审稿人质疑我只用了自博弈对手，AAMAS 实验该怎么补 held-out 对手和种群设置？"
  - "帮我检查这篇博弈论论文的仿真、均衡指标和随机种子报告够不够 AAMAS 的标准"
examples_ar:
  - "استخدم تجارب AAMAS لهذه المهمة"
  - "ساعدني في تطبيق تجارب AAMAS على مشروعي الحالي"
---

# AAMAS Experiments

Use this before submission when the empirical or simulation story is not yet locked. At AAMAS
the experiment exists to test the *interaction* claim, not to top a benchmark.

## Experiment audit

- Map each empirical claim to a game, a self-play run, a population sweep, an ablation, or a
  deviation test.
- Choose opponents deliberately: self-play alone rarely suffices; include held-out opponents,
  population sets, or classical strategies as the claim requires.
- Separate simulations that validate a solution concept (where the equilibrium is known) from
  real or applied studies that show practical multiagent behavior.
- Report uncertainty for stochastic results over both seeds and opponents: standard errors,
  confidence intervals, or paired tests.
- Report the environment, number of agents, training regime, evaluation protocol, metrics,
  hyperparameter ranges, chosen settings, seeds, hardware, software versions, and runtime.
- Add ablations for the interaction mechanism (communication, reward sharing, the payment rule),
  not just cosmetic variants.
- Audit for the mismatch between the strategic claim and the setup: an equilibrium claim tested
  against only one fixed opponent, or a cooperation claim that hides a reward-shaping constant.

## What experiments are for at this venue

- The strongest design shows the interaction under stress: agents that *can* deviate, opponents
  the method did not train against, and populations that vary in size or composition.
- One experiment that lets agents try to exploit the mechanism and fails to profit is worth more
  than five extra environments where nothing strategic is tested.
- Reviewers, often game theorists, check whether the metric matches the claim: convergence to a
  named solution concept, exploitability, social welfare, or regret - not just episodic return.

## Interaction-validation design table

| Interaction claim | Matching experiment | Reject pattern avoided |
|---|---|---|
| Converges to equilibrium | Convergence/exploitability curve under simultaneous adaptation | "Equilibrium asserted, never measured" |
| Mechanism is truthful | Strategic-deviation test: an agent tries to misreport | "Truthfulness proved, never stress-tested" |
| Beats other agents | Round-robin vs held-out opponents and a population | "Self-play only" |
| Emergent cooperation | Sweep over reward/opponent settings with variance | "One seed, one setting, one story" |

## Vignette: a coordination-protocol study

Suppose the paper claims a learned protocol raises cooperation in a repeated public-goods game.
The matching plan: sweep group size and defector fraction for cooperation curves, add held-out
opponents that never appeared in training, and inject a free-rider agent to measure whether it
profits - every panel tied to a numbered claim or definition.

## Statistical reporting floor

- Seeds and replication counts for every stochastic curve; captions must state whether bands are
  standard errors, confidence intervals, or quantiles, and how many opponents were averaged.
- Report the compute actually consumed by self-play, not vague feasibility language.

## Output format

```text
[Experiment readiness] strong / adequate / weak
[Claim -> evidence map] <claim: game / self-play / population / deviation test>
[Missing interaction evidence] <opponents / deviation test / seeds / metric>
[Reproducibility gaps] <hyperparameters / compute / env / seeds>
[Decision-critical next run] <one experiment or simulation>
```
