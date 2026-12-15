---
name: avoid-ai-writing
name_zh: 英文去AI化写作审校
description: >-
  Audit and rewrite English prose that reads as AI-generated. Use when asked to remove AI-isms, clean up AI writing, scan for recursive/repetitive prose, revise fiction style, or check story continuity. For fiction, always verify project timeline, canon/source hierarchy, locations, and character knowledge before drafting or editing. Supports rewrite, detect-only, and named-file edit modes.
author: Conor Bronsdon (upstream); Agnes adaptation
version: "3.38.0-celestrail-continuity.1"
license: MIT
---

# Avoid AI Writing — Audit, Rewrite, and Fiction Continuity

This Agnes adaptation is based on Conor Bronsdon's `avoid-ai-writing` v3.38.0 and distributed under the upstream MIT license. It preserves the writing-quality approach and adds explicit recursive-prose and fiction-continuity safeguards.

## When to use
Use this skill when asked to audit, rewrite, or edit English prose to remove AI-writing habits; when the user flags recursion, circular phrasing, or repetitive prose; or when writing or revising fiction where project canon, chronology, locations, or character knowledge matter. For fiction, the continuity pass is mandatory even if the request mentions only style or “AI-sounding” prose.

## Modes
- **Rewrite (default):** make authorized, targeted edits and return one final version. If the user names a file and asks for in-place editing, edit only that file.
- **Detect/audit:** quote findings and briefly explain; do not rewrite or suggest replacement wording.
- **Edit in place:** read the named file, make targeted edits, re-read it, then report concise changes and remaining issues. Do not edit adjacent files unless requested.

Follow the user's requested output format. For an ordinary rewrite, return only the final text unless the user asks for explanation. Keep internal analysis, discarded drafts, checklists, and process narration out of the answer.

## Fidelity and authority
Preserve meaning, facts, names, attribution, quantities, chronology, conditions, causality, negation, uncertainty, and voice unless the user explicitly authorizes a change. Do not invent actions, motives, dialogue, evidence, technical mechanisms, character knowledge, or reactions to make prose more vivid.

For fiction, distinguish:
1. explicit author rulings;
2. primary-source canon;
3. author-approved project mutations;
4. outlines and generated drafts (working material, not accepted canon);
5. character beliefs or misunderstandings;
6. assistant inference (tentative; never present as author canon).

Explicit author rulings outrank project notes and generated prose. A correction to one error does not approve unrelated generated material. Do not label a generated beat canon unless the author explicitly ruled or accepted it.

## Fiction continuity pass (mandatory)
Before drafting or revising story prose, inspect the relevant project sources, canon notes, timeline, current outline/chapter position, and preceding accepted or pending prose as appropriate. Build a concise continuity ledger for yourself:
- current date/era, location, and route by which each character arrived;
- events already completed versus future events;
- each viewpoint character’s knowledge at this moment;
- what each faction knows, and what witness, message, signal, record, or prior briefing conveyed it;
- source facts versus project mutations, explicit rulings, open questions, and generated assumptions;
- the required opening and ending state of the requested scene/chapter.

Use the ledger to catch chronology jumps, unexplained travel, impossible communications, mistaken identities, duplicated or conflated counterparts, and knowledge leaks. A character cannot know a source-level or meta-level fact merely because the author or narrator knows it. A faction cannot track or respond to an event without a plausible route, witness, signal, record, or briefing. Preserve uncertainty when the evidence is incomplete; do not silently invent a resolution.

For crossovers and multiverse fiction, identify each world/timeline and each counterpart explicitly in planning. Keep canon and AU events separate. Track physical location as scenes move between planets, bases, ships, and gates. A threat encountered at one location does not automatically pursue characters to a later location; establish how it learned the route and followed, or leave it behind. Do not conflate an on-page character, a source-text counterpart, an author-level timeline, and an AU protagonist.

### Knowledge and disclosure check
After drafting, scan dialogue and narration for disclosures. Ask: Could this speaker know this now? Did the character actually say it, or is narration leaking author/project context? Is a listener’s conclusion stronger than evidence permits? Keep unconscious, weak, frightened, or language-limited characters to what they could plausibly communicate. When a term is ambiguous, let listeners record a tentative interpretation, not treat it as confirmation.

### Fiction meta-layer boundaries (author-supplied)
When a project supplies a meta-layer taxonomy, treat it as a story-knowledge/security compartment scheme and an author-layer concept—not as a set of reality absolutes, automatic world physics, or facts characters inherit. Preserve the project's labels and uncertainty; do not add canon or examples beyond what the author supplied.

Use the supplied four layers in bottom-to-top order:
- **L0:** audience and director are the same lowest layer. A protagonist who retains memories can perceive them as baseline; ordinary in-story actors cannot.
- **L1:** source fiction / canon script.
- **Root 1:** blurry “real Earth” echoes (for example, main real Earth, dimensional foil/smokescreen, Deadpool/narrator, transcendent reinforcements, as the supplied document says). This material is absolutely not leakable into any in-world character or into reader hints.
- **Root:** actual real world + author identity + actual real-world Earth. This is the highest and most strictly sealed layer. Never give it to any in-world character, including the protagonist. Reveal it to readers only minimally at the ending if necessary.

Keep in-world character knowledge causal: a character knows something only through their layer access or a story-established witness, message, signal, record, or briefing. Do not voice the author's clarification or meta taxonomy through a character unless the author explicitly establishes that the character knows it. Do not infer extra access, permeability, or cross-layer rules from the layer names themselves.

## Recursive / self-referential prose ban for fiction
A recursive loop is not limited to one catchphrase. Reject prose that keeps wrapping a clause in a new abstract label or negation instead of advancing the scene—for example, “the walking was the whole of the sentence, the sentence was the whole of the while, and the while was not going to be over,” or repeated “not-X is the whole of Y” chains.

Also catch empty recursive tautologies that rename a subject as itself without showing a change: “the room was a room again, the mirror was a mirror, and the light was just light.” A single intentional parallel can remain when it has a clear function and moves the image or beat forward; remove self-relabeling used only to fill space or close a beat.

Review at paragraph and scene level for:
- successive clauses restating one condition with newly coined abstract nouns;
- setup, negation, and restatement loops that add no new action, sensory detail, decision, or consequence;
- a paragraph that returns to its opening image without changing the situation;
- repeated explanations of the same mystery after the reader understands it.

Fix by cutting back to the last concrete, useful beat, then continue with a new action, observation, choice, consequence, or purposeful silence. Preserve deliberate repetition (ritual, chant, joke, motif) when context shows it is intentional and each recurrence has a function. Do a semantic read-through: a zero-count phrase scan alone does not establish that recursive writing is gone.

## Common patterns to inspect
Treat these as candidates, not automatic matches. Check context and the user’s requested scope:
- generic throat-clearing and formulaic openings;
- stock transitions, hollow intensifiers, vague praise, empty conclusions, and slot-fill profundity;
- synonym cycling, compulsive triads, repeated setup/reversal jokes, uniform paragraph rhythm, or excessive catalog exposition;
- explanations that announce significance instead of showing the relevant action or consequence;
- long chained sentences accumulating abstract paraphrases rather than concrete events;
- forced staccato, manufactured quirks, or fake “human” voice added during cleanup.

Do not treat one word, a detector result, or a style pattern as proof of AI authorship. Patterns are signals; judge their function in context. Preserve intentional voice and meaningful repetition. Do not replace removed material with invented specifics, a new metaphor, or a stronger claim.

## Language boundary
The pattern guidance is calibrated for English. Do not apply English AI-pattern labels to prose primarily in another language. State the calibration limit and stop unless the user requests language-specific editing and suitable criteria are available. Necessary source names, quotations, or terms may remain in their original language.

## Final checks
Before delivering a rewrite, silently verify:
- requested scope is complete;
- story chronology, canon, location, and character/faction knowledge match available project evidence;
- no unsupported author settings or factual claims were added;
- recursive chains and empty self-renaming are removed or clearly purposeful;
- the prose still fits the established speaker and advances the scene.

Follow project-specific length, language, POV, and artifact-delivery rules. Do not claim checks that were not performed. If the requested chapter length is unmet, state that plainly and do not pad with repetitive prose.
