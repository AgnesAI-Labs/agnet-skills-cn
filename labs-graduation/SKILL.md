---
name: labs-graduation
name_ar: "ترقية ميزات Labs"
name_zh: "Labs 功能毕业"
description_ar: "أخرج ميزة من Control UI Labs، إما مفعّلة افتراضياً أو مع بقائها معطّلة افتراضياً. استخدم هذه المهارة عند طلب ترقية ميزة Labs أو تخريجها أو إطلاقها."
description: Move a feature out of Control UI Labs, either on by default or still off by default. Use when asked to promote, graduate or ship a Labs feature.
description_zh: "把 Control UI Labs 中的功能转正（默认开启或保持默认关闭）：先由 owner 决定是否离开 Labs、给它安个永久归宿，再移除 Labs 开关。要转正 Labs 功能时使用。"
category: creative
category_name: "Design & Creative"
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
examples:
  - "Graduate this Labs feature"
  - "Promote the feature to default-on"
examples_zh:
  - "把这个 Labs 功能转正"
  - "把这个功能提为默认开启"
examples_ar:
  - "رقِّ ميزة Labs هذه"
  - "رقِّ الميزة لتكون مفعّلة افتراضياً"
author: OpenClaw
version: 1.0.0
tags:
  - labs
  - graduation
  - creative
  - openclaw
license: MIT
---

# Graduate a Labs feature

Graduation removes a feature's Labs switch and makes it a normal feature. Two separate decisions, made by the owner before any code:

1. **Leave Labs:** the feature gets a permanent home (its own settings or plugin page) and loses Labs wording.
2. **Default:** on by default, or still off by default.

Ask which decision the owner wants. Leaving Labs does not imply turning the feature on by default.

## Before the PR

- **Measure cost or risk on the real route** if the feature costs money or tokens, or changes behavior for users who never opted in. Today's numbers from mocks or unit tests are not proof. Use the live measurement the feature's own PRs already established, and put the numbers in the PR body.
- **Settle known defects first.** A broken fork cache can charge every user the uncached cost when a feature becomes default-on.
- **Find the enable path that remains.** After the Labs row goes, users must still be able to turn the feature on from the UI. A bundled plugin uses **Settings → Plugins → <name> → Enable**; a core feature needs its settings page. Add a switch only if none exists.

## The change

1. **Default.** Change it only if the owner chose on by default: a bundled plugin's `enabledByDefault` in `openclaw.plugin.json`, or the core config default. An existing explicit `false` (or the feature's opt-out value) must keep working, and an existing `true` must stay on. Never add a migration that rewrites saved config to change someone's choice.
2. **Labs.** Remove the entry from `ui/src/pages/labs/labs-registry.ts` and everything only it used: `labs-page.tsx` rows or slots, `labs-feature-state.ts` entries, strings and tests.
3. **Docs.** Move the feature's section out of `docs/concepts/experimental-features.md` into its own reference page. Leave a one-paragraph note there with the old anchor, saying it graduated, its default, and where to turn it on. Update the "Labs includes ..." list and the "Currently documented flags" table.
4. **Wording.** Remove "Experimental" and "OpenClaw Labs" from the manifest description, package description, README, plugin summary, and any user- or model-facing text such as prompt prefixes.
5. **Generated files.** Regenerate, never hand-merge: `pnpm config:docs:gen`, `pnpm plugins:inventory:gen`. Control UI locale artifacts (`*.meta.json`, `*.tm.jsonl`, `catalog-fallbacks.json`) stay out of the PR per `ui/AGENTS.md`; the locale refresh workflow updates them. `pnpm ui:i18n:verify` must pass.
6. **Upgrade proof.** Only for a default change: prove across a real upgrade that no saved entry gets the new default, an explicit off stays off, and an explicit on stays on. A default that stays the same needs no upgrade case.

## Proof in the PR

- Control UI screenshots, inspected for private data before upload: Labs before and after, and the enable path working on a real Gateway. Publish them through the [PR media workflow](../openclaw-pr-maintainer/references/media.md), which checks the available upload route.
- The enable path tested end to end: the switch saves the expected config and takes effect without a restart.
- The feature's tests and the Labs page tests pass.
- Check documented limits against all enabled triggers. For example, Advisor can run on a tool-call count as well as a timer.

## After merge

The new location only appears in builds that include the merge. Tell users the exact path, and that older builds still show the Labs switch.
