---
name: "one-problem-prd"
name_zh: "单一问题 PRD"
description: "Focus the next release on ONE problem for ONE user, with how you'll measure success in production decided before anything gets built. Works from a brain dump for a new app, from an existing app (its PRD, code, backlog, feedback and data), or from a PRD you already have that needs priorities, a target user and a measure. Writes the one problem and its measure at the top of PRD.md and moves everything else under Later. Use when starting an app, an MVP or the next release, when a PRD or backlog has too much in it, or when the user says \"plan this\", \"what should we build next\", \"prioritise this PRD\", \"who is this for\" or \"I keep adding features and never ship\". For a full product PRD with evidence and hypotheses, use plan-create-prd instead."
description_zh: "让下一个发布聚焦到一个用户的一个问题上，并在动工之前就定好如何在生产环境衡量成功。输入可以是对新应用的一通头脑风暴，也可以来自现有应用（其 PRD、代码、backlog、反馈与数据），或来自一份已有、但需要确定优先级、目标用户和衡量指标的 PRD。把这个问题及其衡量指标写在 PRD.md 顶部，其余内容移到 Later 下。适用于启动一个应用、MVP 或下一个发布，PRD 或 backlog 里内容过多，或用户说 “plan this”、“what should we build next”、“prioritise this PRD”、“who is this for”、“I keep adding features and never ship” 时。需要带证据和假设的完整产品 PRD，请改用 plan-create-prd。"
author: "coleam00"
version: "1.0.0"
license: MIT
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "one"
  - "problem"
  - "prd"
  - "development"
examples:
  - "Use one problem prd for this task"
  - "Help me apply one problem prd to my current project"
examples_zh:
  - "使用一问题 PRD处理此任务"
  - "帮助我将一问题 PRD应用到当前项目中"
---

# One problem PRD

**Input**: $ARGUMENTS

A coding agent can build almost anything you ask for, so the hard part is deciding what NOT to build yet. This skill
points the next piece of work at one problem and makes sure you can tell, once it's live, whether it worked.

Ask one question at a time and wait for the answer. Never answer for the user.

## 1. Collect the candidate problems

Start from whatever exists. If the input is empty, look for `PRD.md` (or a path the user names) before asking.

- **New app:** ask for everything they're picturing: the whole app, every problem, every idea. Don't filter yet.
- **Existing app:** read the current PRD, skim the codebase for what is already live, and pull in what users are
  running into: open issues, support requests, feedback, and production data if you can query it. Ask the user what
  is on their mind for the next release.
- **An existing PRD to prioritise:** read it end to end. Turn every feature and goal into the problem behind it
  ("Team invites" -> "freelancers with an assistant can't share invoices"). Note what the PRD never says: who it is
  for, which problem comes first, how success is measured.

Play back the candidate problems, one line each, marking which are already solved in the live app.

## 2. Pick the user and the one problem

1. **Who is this for?** Themselves, someone they know, or one specific kind of user. For an existing app, the users
   it actually has (or should have), not everyone.
2. **Which ONE problem, if it were the only thing solved, would make that person start using the app (or use it
   more) right away?** Usually a costly mistake they keep making, or something they can't do at all today.
3. **What happens today?** What they do instead, and what it costs them. For an existing app, show the evidence:
   the issue count, the support thread, the number in the data.

If they want more than one: "If you could only ship one this cycle, which one?" When candidates compete, ask of
each: "Who runs into this, and what happens to them if we don't fix it?" Many users and something bad wins.

## 3. Decide how you'll measure success in production

Agree on this before planning a single feature. Pick the one that fits:

- **A number in the data:** a query on production data (for example "share of last month's invoices paid late"),
  with today's value and the target ("cut it in half next month").
- **An A/B test:** when the change can go to half the users (a faster page, a new reminder), say what you compare
  and for how long.
- **A tool for yourself:** the test is whether you still use it two weeks from now.

Then prove you can measure it: write the query against the real schema and run it (production data for an existing
app, test data for a new one). If the data isn't there (no table, column or event), recording it becomes the first
task of the release.

## 4. Write the top of the PRD

At the very top of `PRD.md`, above any features, kept there for the whole cycle:

```markdown
## The one problem
**Who:** <the user>
**Problem:** <what goes wrong today, in their words>

## How we'll measure success in production
**Measure:** <the query, the A/B test, or "do I still use it in two weeks">
**Today:** <current value>
**Target:** <the value that means it worked, and when you check>

## Later
- <every other candidate problem>
```

For an existing PRD, edit it in place: add these sections at the top and move every feature that doesn't serve the
one problem under `## Later`, worded as the problem it solves. Delete nothing. Show the user the diff before saving.

## 5. Plan only that

Plan the smallest thing that solves the one problem, plus whatever is needed to measure it. When a new feature comes
up along the way (from the user or from the agent), ask the same question as in step 2: "Who runs into this, and
what happens to them if we don't build it?" Unless the answer is many users and something bad, it goes under
`## Later`.

## 6. After it ships

Check the measure on the date you set.

- **It worked:** record the result in the PRD and pick the next problem from `## Later` (back to step 2).
- **It didn't:** don't ship five fixes at once. Find out why (talk to the user, or look at what they actually did),
  pick the next single change, and measure again, so you know what actually solved it.

This skill sets the target user, the one problem and its measure, and the scope of one release, nothing more.
Architecture, tasks and the build come after, with whatever planning flow you already use.
