---
name: match-novel-voice
description: >-
  Draft, continue, or revise story prose so it matches the user's established novel voice,
  learned from their existing chapters and project canon files rather than generic AI prose.
  Use when the user asks to write or continue a chapter, draft new scenes, revise fiction,
  or make different AI models produce more consistent prose for the same project. Infers
  narrator register, POV conventions, sentence rhythm, dialogue mechanics, sensory-detail
  density, and banned AI-tell phrases from existing manuscript chapters and canon/timeline
  documents. Do NOT trigger for emails, memos, or non-fiction content; use
  match-my-writing-style for those.
category: writing
license: MIT
author: Agnes
version: '0.1.0'
tags:
  - writing
  - fiction
  - novel
  - style
  - continuity
installation_notes: >-
  Pure instructions skill — no scripts, no dependencies. Requires manuscript chapter files
  and (ideally) canon/continuity planning files present in the project workspace so the voice
  can be sampled. Works best when chapters already exist to learn from; for a brand-new
  project with no chapters yet, fall back to a natural, direct human register and flag that
  no established voice was available to match.
---

# Match Novel Voice — Anchor fiction drafts on the user's established manuscript voice

Write, continue, or revise story prose so it sounds like the user's own chapters, not like a
random AI model's default prose. This skill replaces the email/Gmail-based version of
match-my-writing-style for fiction work: the style source is the user's existing story
chapters (and their project's canon/continuity planning files), not sent emails.

The goal is cross-model consistency: when different AI models draft different chapters of
the same project, each one should converge on the established voice established by the
chapters that already exist, rather than each model imposing its own generic register.

## What it is and isn't

This skill is a **voice-matching** tool for fiction. It learns the user's established
narrator conventions from existing manuscript chapters and applies them to new drafts. It
is not a continuity/plot tool on its own (that's the project's canon and timeline files' job),
but it **must** read those files before drafting so the voice it produces doesn't contradict
the established facts (see the canon/timeline gate below). It is also not a general style
skill for non-fiction, emails, or memos — use match-my-writing-style for those instead.

## Prerequisites

1. **Existing chapters to sample from.** The project's manuscript files (e.g. a chapters/
   folder, a full-prose archive, or individual chapter files). Without at least a few
   chapters already written, there's no established voice to match; in that case, say so
   plainly and draft in a natural, direct human register instead, flagging that no prior
   voice was available to anchor on.
2. **Canonn/continuity planning files, if the project has them.** Many fiction projects keep
   files like a timeline, canon ledger, character sheets, or a story bible (often under a
   planning/ or similar folder). These are the pinned source of truth for what has already
   happened, who characters are, and what's currently in progress. Read them before drafting
   or revising, per the canon/timeline gate below — not just the last chapter's text.

## Workflow

### 1. Sample the established voice

Read a representative sample of the user's existing chapters (aim for the most recent few,
and at least one chapter from an earlier part of the project if the voice has evolved). From
that sample, extract:

- **Narrator register & POV.** Close third, first person, limited third, omniscient — which
  one the project actually uses, and how close the narration sits to the character's
  interiority (head-hop tendencies, free indirect style, etc.).
- **Sentence & paragraph rhythm.** Average sentence length, how paragraphs are broken up,
  whether the prose favors short clipped beats or longer layered sentences, scene vs.
  summary balance.
- **Dialogue mechanics.** Tag style ("he said" vs. "said he" vs. untagged), how speech is
  broken up across paragraphs, em-dash/colon usage in dialogue, whether characters' speech
  is realistically clipped or fully punctuated.
- **Sensory detail & concreteness.** How the existing chapters anchor scenes in specific,
  physical detail ("mechanism-on-screen" style — concrete action and sensation) versus
  abstract/emotional summarization.
- **Vocabulary register.** Plain vs. formal diction, contractions, technical jargon level,
  any signature phrases or turn-of-phrases that recur.
- **Character-specific voice, if multiple POVs exist.** Note distinct voices per POV
  character so a new draft in that POV matches that character's established narration,
  not just the overall project style.
- **Banned/AI-tell phrases already avoided in the manuscript.** Words or constructions the
  existing chapters demonstrably don't use (this often overlaps with generic AI-isms;
  coordinate with the avoid-ai-writing skill if available — but the source of truth for what
  to avoid here is what the *chapters* already avoid, not a generic catalog alone).

### 2. Canon/timeline gate (blocking)

Before drafting or revising any new prose, read the project's pinned state documents — its
canon/continuity ledger and its timeline/progression file, whichever the project keeps
(e.g. a planning/ folder with files like TIMELINE.md, SOURCE_CANON.md, STORY_BIBLE.md,
CHARACTER_SHEETS.md, or equivalent). The purpose: the new prose must not contradict what
has already been established (dates, events, who-knows-what, character states), and it
must advance or stay consistent with where the story currently sits in its own timeline —
not just match the immediately preceding chapter's content.

If no canon/timeline files exist for the project, say so and proceed using only the
existing chapters as the continuity reference; don't invent a canon ledger to paper over
the gap.

### 3. Draft in the established voice

Write or revise the requested prose so it:
- Matches the sampled narrator register, POV, rhythm, dialogue mechanics, and detail density
  from step 1.
- Respects the canon/timeline gate from step 2 — no contradicting established facts, no
  backdating events, no a character acting on information they haven't yet learned.
- Avoids the banned/AI-tell phrases identified in step 1 (and, if the avoid-ai-writing skill
  is available and relevant, its general P0/P1 patterns as a second check).
- Stays scene- and dialogue-forward with concrete sensory anchoring, per the established
  chapters' style — not a wall of abstract summary.

Work in short, bounded chunks (roughly 500–700 words each) rather than one long single pass,
checking each chunk against the sampled voice before moving on. If a chunk keeps drifting
into generic AI register or contradicts canon, discard and re-anchor on a different scene
or POV rather than patching it in place.

### 4. Report what you matched (concise, non-blocking)

Below the delivered draft, add a compact snapshot (3–5 bullets max) covering: which
chapters/files you sampled for voice, which canon/timeline files you checked for continuity,
and anything you deliberately left ambiguous or flagged as unresolved (e.g. a detail not
covered by the existing canon, a character's knowledge state that's unclear).

On subsequent drafts in the same project/session, skip repeating the snapshot unless the
user asks to see it or you approximated a POV/format the sampled chapters haven't
established yet — in which case note the approximation in one line under the draft.

## What NOT to do

- Don't invent narrator voice details the existing chapters don't establish — if a
  character's inner register is unclear, flag it and write conservatively rather than
  making up a distinct voice on the spot.
- Don't gate the user's drafting request behind a multi-question "what's your writing
  style" survey. Sample from the chapters; that's the whole point of this skill.
- Don't silently contradict canon/timeline to make a scene work; surface the conflict and
  ask, or adjust the scene to fit the established facts.
- Don't mix in non-fiction register (corporate clichés, memo-formality) just because the
  draft is being requested casually — the target is the manuscript's own voice.
- Don't treat this as a substitute for the project's own canon/continuity system; this skill
  reads and respects that system, it doesn't replace or update it on its own unless the
  user explicitly asks for a continuity/planning edit too.

## Relationship to other skills

- **avoid-ai-writing** — general-purpose AI-ism removal for English prose; use it as a
  second pass if available, but the primary source for "what to avoid" in this project is
  what the user's own chapters already avoid, not just a generic catalog.
- **match-my-writing-style** — the email/message/memo version of this skill; use that one
  for non-fiction communication tasks, not for novel chapters.
- **Project canon/timeline files** (project-specific, not a skill) — the pinned factual
  source of truth; always read before drafting, per the gate in step 2.
