# Shipped-feature launch promotion

Turn a shipped feature or release into short launch copy shaped for each channel. Draft in chat only; the human ships. Never post, publish, schedule, commit, or open a PR. Personal founder narratives are out of scope, so say so instead of drafting them. Long-form deep-dives and journalist pitch packages are out of scope when supplied material (voice, newsroom angle) is missing; ask for the missing material rather than inventing it. Durable landing, UI, or voice-chart copy belongs to `copywriting`.

## Figuring out what shipped

Use the user's supplied notes or argument as the source of truth (preferring factual release notes from `developer-release-communication` when provided). When no summary is supplied, derive what shipped from available local context:

- `gh pr view --json title,body,url` for the merged or active PR
- `git diff main...HEAD --stat` for notable changes
- Top or `[Unreleased]` entry in `docs/changelog.md`, `CHANGELOG.md`, or equivalent
- `git log --oneline -15` for the arc of the change

Skip unavailable sources and use the rest. Only if zero sources yield a confident user-facing value summary, ask one short question and stop.

## Channel shapes and drafting order

1. Write a 1 to 3 sentence summary of user-facing value (what users can do now that they could not before, and why they care), stating outcome rather than implementation.
2. Pick channels: default to an X post (or short thread) plus a one-line changelog/release blurb, or draft the user-named channels (`LinkedIn`, `email`, `blog intro`, `demo script`), scaling count to the size of the change.
3. Lead every piece with the user-facing outcome, one idea per piece, plain active language, zero windup or AI tells, and one clear CTA where the channel supports it. Never reuse one draft verbatim across channels.
4. Match each channel's shape, producing one strong draft per channel by default (up to 3 when asked):
   - X: value in the first line across 1 to 3 tight lines, threading only when multiple beats earn their line, with 0 to 2 hashtags only if expected.
   - Changelog or release blurb: one declarative, non-promotional line naming the new capability.
   - LinkedIn: one short paragraph with a human angle before the capability, warmer than X.
   - Email: benefit-stating subject, 2 to 4 sentence body, and one CTA.
   - Blog intro: one opening paragraph framing the problem and capability without writing the full post.
   - Demo script: 3 to 6 spoken beats (hook, problem, action, payoff).

If a channel cannot be drafted, return every channel that succeeded and name the failed channel with its reason. Present drafts as copy-pasteable blocks labeled by channel, with a revision offer at the end.
