---
name: "orgstud-literature-positioning"
name_ar: "تحديد موقع الأدبيات في OrgStud"
description: >-
  Use when staking the contribution of an Organization Studies (OS) manuscript against the specific theoretical conversation it joins — what the field knows, what it misses, and the precise gap this paper closes. Positions the argument; it does not build the theory (see orgstud-theory-development) or run analysis.
author: "brycewang-stanford"
version: "1.0.0"
license: MIT
category: education
category_name: Education & Research
category_name_zh: 教育科研
category_name_ar: "التعليم والبحث"
tags:
  - orgstud
  - literature
  - positioning
examples:
  - Use orgstud literature positioning for this task
  - Help me apply orgstud literature positioning to my current project
name_zh: "《Organization Studies》文献定位"
description_ar: "استخدمه عند تثبيت مساهمة مخطوطة Organization Studies (OS) مقابل الحوار النظري المحدد الذي تنضم إليه — ما يعرفه المجال، وما يفوته، والفجوة الدقيقة التي تسدّها هذه الورقة. يحدد موقع الحجة؛ ولا يبني النظرية (راجع orgstud-theory-development) ولا يشغّل التحليل."
description_zh: "做好 Organization Studies 的文献定位：确定论文加入的具体理论对话，论证该领域的已知、所缺和本文补上的精确缺口。文献部分不是中立综述，而是为理论主张赢得资格的论证；技能帮助识别正确的对话者、准确且善意地解读其工作，并回应“这不早就知道了吗”类质疑。"
examples_zh:
  - "我的文献综述像在列清单，帮我按 Organization Studies 的标准把它改成有论证的对话定位"
  - "审稿人说我没真正接上制度理论经典，帮我重新定位 Organization Studies 稿件"
examples_ar:
  - "استخدم تحديد موقع الأدبيات في OrgStud لهذه المهمة"
  - "ساعدني في تطبيق تحديد موقع الأدبيات في OrgStud على مشروعي الحالي"
---

# Literature Positioning (orgstud-literature-positioning)

## When to trigger

- The theory exists (from `orgstud-theory-development`) but the paper does not say *whose conversation* it advances or *what it changes*
- The literature review is a catalogue ("X did A, Y did B, Z did C") with no argument
- A reviewer says "this is well-known," "you're not engaging the right literature," or "what's new relative to [canonical OS work]?"
- The framing claims to advance institutional/process/practice theory but cites it only in passing

## Positioning is an argument, not a survey

At OS, the literature section is where you **earn the right to make a theoretical claim**. It is not a neutral map of prior work; it is a constructed account of a *specific conversation* that sets up exactly the gap your theory fills. OS reviewers — often the very scholars who built these conversations — judge whether you have (1) identified the *right* interlocutors, (2) read them accurately and generously, and (3) located a gap that is real, non-trivial, and closable with your evidence.

The standard OS move: **synthesize the conversation into a tension or unresolved problem**, then show that existing accounts cannot resolve it, then position your mechanism as the resolution. This is the inverse of a "gap-spotting" list. A gap stated as "no one has studied X in setting Y" is weak at OS; a gap stated as "the field assumes A, but phenomenon B shows A cannot hold, so we need a new account of C" is strong.

## Locate the conversation precisely

OS conversations are bounded and have canonical anchors. Name yours:

- **Neo-institutional theory** — logics, work, change, maintenance, complexity (e.g., the legitimacy/isomorphism lineage, institutional work, logics multiplicity)
- **Process & practice theory** — organizing as becoming; strategy-as-practice; routines dynamics; the Langley/Tsoukas process tradition
- **Sensemaking** — the Weickian lineage; sensegiving; equivocality and enactment
- **Critical & power** — Foucauldian discipline, critical management studies, ideology, control
- **Discourse / narrative / categories** — meaning, classification, and communicative constitution

State which one (or which *bridge* between two) you advance, with its key works. Vague positioning ("the organizations literature") reads as not knowing the field.

## Differentiate from sibling outlets in the framing

The same phenomenon is studied differently across venues; your framing must signal OS, not a sibling. Against **ASQ**, foreground process/critical/European theorizing over the US variance template. Against **Organization Science**, foreground interpretive/sociological theory over modeling and multi-paradigm breadth. Against **JMS**, foreground a sharper single theoretical conversation over pluralist breadth. Against **AMR**, show your *empirical* material does theoretical work (AMR is theory-only). The reviewer should never think "this belongs at a different journal."

## Checklist

- [ ] The section is an argument that builds to a tension/problem, not a catalogue of prior studies
- [ ] The specific OS conversation is named with its canonical anchors
- [ ] The gap is stated as an unresolved tension/assumption-failure, not "no one has studied X"
- [ ] Interlocutors are read accurately and generously (no straw-manning the field)
- [ ] The framing signals OS, not ASQ / Org Science / JMS / AMR
- [ ] The positioned gap is exactly what the theory + evidence can close
- [ ] Citations are real; no invented exemplars (verify in the archive/DOI)

## Anti-patterns

- "Gap-spotting" by setting/population ("understudied in healthcare") instead of by theoretical tension
- A literature catalogue with no synthesizing argument
- Claiming to advance a tradition while engaging it only superficially
- Straw-manning prior work so your contribution looks bigger than it is
- Positioning so broad ("the management literature") that no OS conversation is identifiable
- Framing that would read equally well at a US empirical journal — losing the OS signature

## Worked vignette: from gap-spotting to tension (illustrative)

A study of how a hospital merged two clinical units first framed its gap as "post-merger integration is understudied in healthcare." An OS reviewer would read that as an empirical gap, not a theoretical one. The repositioned framing instead synthesized the institutional-logics conversation into a tension: *the literature assumes competing logics are either segregated or blended, yet the case shows actors holding both as a deliberate, ongoing accomplishment that neither segregation nor blending describes.* Now the gap is an assumption-failure in a named conversation, and the paper's process model of "sustained holding" is positioned as its resolution. Same data, very different OS prospects.

## Output format

```text
【Conversation】the specific OS literature + canonical anchors
【Synthesized tension】the unresolved problem/assumption the field cannot currently resolve
【Gap】stated as tension/assumption-failure (not "understudied")
【Your move】how the theory resolves the tension
【Sibling differentiation】why OS not ASQ / Org Science / JMS / AMR
【Next skill】orgstud-methods
```
