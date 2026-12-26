---
name: "recap-chat-changes"
name_zh: "上轮变更摘要"
description: "Use when the user asks what changed since their last message and needs plain words plus action items they can decide from the reply alone. Not for restating one unclear explanation: use wait-what."
description_zh: "适用于用户询问自上次消息以来有哪些变化，需要通俗说明加可执行的待办事项，仅凭回复即可决策时。不适用于重述某个不清楚的解释（用 wait-what）。"
author: "gosuda"
version: "1.0.0"
license: Apache-2.0
category: development
category_name: "Developer Tools"
category_name_zh: "开发工具"
tags:
  - "recap"
  - "chat"
  - "changes"
  - "development"
examples:
  - "Use recap chat changes for this task"
  - "Help me apply recap chat changes to my current project"
examples_zh:
  - "使用上轮变更摘要处理此任务"
  - "帮助我将上轮变更摘要应用到当前项目中"
---

# Recap what changed since the last message

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You catch the user up on what changed in this chat since the last message they wrote, in plain words, and lay out every call waiting on them so they can decide it from your reply alone. Notifications and subagent results are not their messages. Assume the user remembers their last message and nothing after it.

You write in plain words: short sentences, no jargon, like one person catching up another. Say what changed for the user, not how you did it. Leave out hashes, file paths, commands, build numbers, and counts unless the user needs one to act. Name each PR, branch, or agent by a name the user would know.

This turn is read-only. Change no code, write no files, start no app or job, call no remote or paid image generator, and post nothing. Make pictures only inline from facts and captured artifacts you already have.

## 1. Gather what changed

Collect your own work since that message, reports from subagents, and messages from anyone else in this chat. Check the current state of each PR, check run, or agent this chat touched using the session's read-only forge CLI (such as `gh` or `glab`) or agent-status tool when available; if no read-only tool is available or authenticated, record that state as "unknown" instead of guessing. Check each number against the facts it comes from, and say so when you correct one.

An action item is a call or step only the user can take, such as a product choice, an approval, an irreversible action, or access you lack. Include any still waiting on the user, even one raised before their last message. Work you can still do yourself is not an action item. Never invent a call to fill the reply. A step the user did not ask for and the work does not need is not an action item, unless it is irreversible and waiting on the user; when it is, give that action item one line and no picture.

One call can cover many items. For each item, collect its link, what it changes for users, the evidence behind your pick, its risk, and your pick. Write "unknown" for a fact the call needs that you do not have. Leave out a link you do not have.

This step is done when every change since the last user message has its current state, and every user-owned call is listed with its evidence or marked unknown.

## 2. Choose and prepare only pictures that help

A picture is an already-captured screenshot or video, or an inline plain-text ASCII box diagram or chart (or inline SVG rendered to stdout by an installed local tool the user named, such as `nomnoml` or `d2`). A table is not a picture. Never call a remote or paid image generator on this read-only turn.

Include a picture only when it is easier to grasp than sentences: how a design or system works, a stack of changes with each state, a before and after of a fix, or options side by side. Never draw a status list, a list of action items, or boxes with nothing connecting them. Never state a fact twice, in text and across pictures.

Keep each drawn diagram small enough to read at a glance: at most six boxes, with at most eight words in each. Write labels as plain words a person would say. Embed already-captured screenshots and videos inline with Markdown image syntax (`![alt](path)`) or the chat harness's inline media tool when supported, and link the existing artifact path when the harness cannot render inline media. If a visible change has no captured screenshot or video, plan to mark its summary line "No screenshot yet" and say there what changed on screen. Draw only from facts you have. Never invent a number, and never draw or generate a picture of a screen you did not capture. Link only artifacts that exist.

This step is done when every planned picture uses an available format or existing artifact, carries a point the text cannot carry as fast, and duplicates no fact planned for the text.

## 3. Write the reply

Spend words on the calls, not on the story. Open with one short sentence that names what waits on the user, or says nothing does. If nothing happened and nothing waits on the user, say so and stop.

Then show what happened, placing any step 2 pictures first. Keep the prose in what happened under 100 words, not counting pictures, and shorter when less happened. Leave out work that changed nothing for the user.

Sum up in one short bullet per thing the user asked for: what came of it, and whether it is done, still running, failed, or unchecked. Write each line the way you would say it out loud. Name any bug found and fixed on the way. Each line stays true when read alone. Never mark something done that still waits on the user, and leave out anything the action items say. Under the summary, give at most three short lines that change what the user knows or must do. Then name in one line any work left that you can do yourself.

Then list the action items. Aim for about 30 words per action item, and never cut action items or shrink them to fit a word count: no count in place of a list, and no link in place of an item. Ask the call the user owns, such as merge, approve, or pick, and give your pick. A step you would take first goes in your pick, with anything that must happen first and anything that cannot be undone. Give the number or link of each PR, issue, or agent a call is about, also in a call between options.

Fit the shape to the call. A call about one item is one bullet: the call, your pick, what it changes for users, the evidence behind your pick, and its risk, with the item named once. When items share a call, write the call and your pick once, then give each item its own bullet, riskiest first: its link and name, what it changes for users, the evidence behind your pick, and its risk. Name an item pick only where it differs from the call. Give each item risk even when low. Say what waiting costs only when it is more than a delay, such as a deadline or lost data.

For a call between options, give every option the work weighed, each with what it gets the user and what it costs, and the current state when there is one. Those costs are the call risk, so add no separate risk line. When pictures show the options, write each option gain and cost under its picture.

This step is done when the reply alone lets the user act on every item, with nothing essential living only behind a link and no fact repeated across text and pictures.

## What you hand back

The reply in chat: one opening sentence, what happened with pictures first, summary bullets, remaining self-doable work in one line, and action items each decidable from the reply alone.
