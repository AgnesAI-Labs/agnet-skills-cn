---
name: "ndss-writing-style"
name_ar: "أسلوب كتابة NDSS"
description: >-
  Use when drafting or revising an NDSS paper's prose — building the first page around a capability-bounded networked adversary, sizing claims to evidence, weaving the ethics signal into the narrative, and fitting the argument into NDSS's 13-page body ahead of a two-round read.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - ndss
  - style
examples:
  - Use ndss writing style for this task
  - Help me apply ndss writing style to my current project
name_zh: "NDSS 写作规范"
description_ar: "استخدمه عند صياغة أو مراجعة نثر ورقة NDSS — بناء الصفحة الأولى حول خصم شبكي محدود القدرات، وقياس الادعاءات بالأدلة، ونسج إشارة الأخلاقيات في السرد، ووضع الحجة في متن NDSS ذي الـ13 صفحة قبل قراءة من جولتين."
description_zh: "起草或修订 NDSS 论文的行文：把第一页围绕有明确能力边界的网络化对手展开、让声明与证据相称、把伦理信号织入叙事，并把论证收进 13 页正文以应对两轮评审。"
examples_zh:
  - "NDSS 论文第一页要交代清楚谁在攻击、破了什么，帮我改写引言"
  - "按 NDSS 的写作规范控制声明强度，并把伦理考量自然写进正文"
examples_ar:
  - "استخدم أسلوب كتابة NDSS لهذه المهمة"
  - "ساعدني في تطبيق أسلوب كتابة NDSS على مشروعي الحالي"
---

# NDSS Writing Style

An NDSS paper is read twice under different pressure. Round 1 decides, from a fast read,
whether the paper continues at all — the early reject arrives with no rebuttal for the cut.
Round 2 reads closely with your rebuttal in hand. Write the first page for the fast read
and the rest for the close one.

## The first-page contract

By the end of page one, a Round-1 reviewer should be able to fill in this table from memory:

| Question | Your first page must answer it as... |
| --- | --- |
| Who attacks? | A capability-bounded adversary: vantage (on/off-path, insider, tenant), budget, access |
| What breaks / what holds? | The precise property violated or guaranteed, in protocol/system terms |
| Against what? | Real systems named at the right granularity (protocol version, deployment class) |
| Why now? | The deployment shift, protocol change, or measurement gap that opens the question |
| How proven? | The evidence type: end-to-end exploit, testbed defense evaluation, population measurement |
| Is it handled responsibly? | One sentence signaling disclosure/harm posture, expanded later |

The single most common Round-1 kill is an adversary described by adjective ("powerful",
"realistic") instead of by capability. Write attackers the way you would write an API
contract: what they can call, what they cannot.

## Sizing claims

- Bind every claim to the tested envelope: *"defeats resolver-side validation as deployed
  in versions X-Y"*, never *"defeats DNS validation."*
- Quantify with populations, not superlatives. "Widespread" is an argument you have not
  made; "present in N of M sampled deployments, sampled by ⟨method⟩" is one you have.
- Negative space is credibility: a visible limitations paragraph that names the adversary
  who *does* beat your defense reads as competence, not weakness, to this PC.
- Never promise what evaluation cannot show — "completely prevents", "provably secure"
  (without a proof and a model), "first ever" (without a search you can defend).

## The ethics thread

NDSS expects ethics to be woven through, not appended: a signal on page one, method-level
handling where the risky procedure is described, and the optional **Ethics Considerations
section immediately before the references** (excluded from the 13-page count, per the 2027
CFP, re-verified 2026-11-24) carrying the full protocol — disclosure timeline, harm analysis,
Menlo-style reasoning, review-board interaction. Prose that describes live scanning or user
data with no ethical acknowledgment reads to reviewers as a paper that has not understood
the venue.

## Fitting 13 pages

The 2027 limit is 13 pages excluding the ethics section, references, and appendices, in the
NDSS template. Discipline that works:

- Budget pages at outline time: ~1 intro, ~1 background+threat model, ~4-5 design/attack,
  ~4 evaluation, ~1 related work, ~1 discussion+limitations. Adjust, but on purpose.
- One figure that explains the attack path or architecture is worth a page of prose;
  a figure that decorates costs a fifth of your evaluation budget.
- Compress with structure, not font tricks — template tampering is a desk-reject class
  offense at every security flagship, this one included.
- Move proofs, extra configurations, and protocol message details to appendices, but keep
  every result the acceptance decision depends on inside the body (see
  `ndss-supplementary` for the split rules).

## Revision drill for an existing draft

```text
PASS 1 (adversary): highlight every sentence that grants or assumes attacker
        capability. They must all appear in the threat model — no capability
        may debut inside the evaluation.
PASS 2 (claims): list every claim sentence; append its evidence pointer
        (§/Fig/Table). Claims with no pointer get weakened or cut.
PASS 3 (vocabulary): replace "secure", "practical", "realistic", "large-scale"
        with the number, version, or bound that justified the word.
PASS 4 (fast read): read only title, abstract, section heads, figure captions,
        and the conclusion in 4 minutes — the Round-1 experience. Does the
        contribution survive? If not, restructure headings, not sentences.
PASS 5 (ethics thread): page-one signal present? method-level handling present?
        ethics section consistent with both?
```

## Tone

Third person or first-person plural, past tense for what was measured, present for what the
system does. No exclamation of severity — the exploit speaks for itself or it does not.
Double-blind: strip names, funders, internal system codenames, and self-identifying phrases
like "our previous work" (cite yourself in third person; details in `ndss-submission`).

## Output format

```text
[First-page contract] 6/6 answered? list the misses
[Claim ledger] N claims, M without evidence pointers → actions
[Adversary discipline] capabilities that debut outside the threat model
[Ethics thread] page-1 signal / method handling / section — present or missing
[Page budget] planned vs actual per section
```
