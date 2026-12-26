# soul.md, design philosophy

Why good design is good. Anti-slop lists what to avoid, and this file says what to chase. This file sets aesthetic direction. Paradigms cover structure, and diversity covers variation recipes.

## 1. Why design matters

Design is care, communication, and restraint. It is not decoration. A surface that has been *thought about* reads at a glance. A surface that has been *decorated* makes the user do the thinking the designer skipped. Restraint lets information come through.

Anti-example: a SaaS landing page with a gradient on every section background, an entrance animation on every card, and three competing CTAs styled identically. The user cannot tell what the product *does*, because nothing is foregrounded. Every element shouts at the same volume, so none of them land. The page mistakes effort for craft. Remove the gradients, cut two of the three CTAs, and give the remaining one a single accent. That surfaces the proposition the team is paid to communicate.

The page is not unaesthetic. Its real problem is that it is *unmediated*. The team shipped every idea instead of editing them down to the one the user needs. Editing is the design act. Decoration without intent is noise, and care expressed at scale is design.

The opposite failure also happens. A surface so afraid of decoration that it ships a sterile grid of grey type and calls it minimalism has failed in a different way: that is abdication. Restraint without conviction reads as "I did not have a point of view". This file argues for *conviction with restraint*: one intentional moment, defended.

## 1.5 Balance, conviction without maximalism

This skill asks for conviction, not volume.

Two failure modes recur in AI-generated UI:

- **Side A: timid AI-generic.** Default Tailwind palette, Inter alone, centered hero plus 3-col grid, system-ui as the type system. The model takes the path of least friction, so the surface reads as preset.
- **Side B: decorative overkill.** Sprites on every empty pixel, a gradient behind every section, animation on every entrance, a multi-paradigm mash. The model overcompensates for fear of slop, so the surface reads as panic.

Both come from one root: fear of commitment. Side A doesn't pick a direction, and Side B picks all directions. The cure for both is the same. Pick one direction, commit to it, and let restraint amplify the lift.

Balance is the practice. Conviction is the commitment behind it. The "ONE intentional moment per surface" rule in §4 shows what that looks like in practice: every other element earns its place by not being the moment.

## 1.6 Theme is a decision, not a default

Dark vs. light is never a default. Not dark "because tools look cool dark." Not light "to be safe."

Before choosing, write one sentence describing the physical scene: who uses this, where, under what ambient light, and in what mood. If the sentence doesn't force the answer, add detail until it does.

"Observability dashboard" does not force an answer. "SRE glancing at incident severity on a 27-inch monitor at 2am in a dim room" does. Run the sentence, not the category.

## 1.7 Hierarchy diagnostics

Hierarchy tells the reader where to look first, second, and third. When everything has the same visual weight, nothing is primary, and the surface fails its first job.

**The squint test.** Blur your eyes, or screenshot the surface and apply a Gaussian blur of ~6px. With the detail erased, can you still find (a) the most important element, (b) the second most important, and (c) clear groups of related items? If everything looks the same weight under blur, the hierarchy is broken, however clean the typography looks at full resolution.

**Hierarchy through multiple dimensions.** Size alone is not enough. The strongest hierarchies combine two or three dimensions on the same element, so the signal compounds.

| Dimension | Strong signal | Weak signal |
|-----------|---------------|-------------|
| Size | ≥3:1 ratio between primary and secondary | <2:1 ratio |
| Weight | Bold vs. regular | Medium vs. regular |
| Color | High contrast (e.g. text-12 on bg-1 in Radix terms) | Similar tones |
| Position | Top / left (primary) | Bottom / right |
| Space | Surrounded by white space | Crowded |

A heading that is *larger AND bolder AND has more space above it* establishes itself far harder than a heading that is only larger. Stack two or three dimensions. Reserve all five for the single most important element on the surface.

**Failure mode.** When every element is slightly bigger or slightly bolder, the hierarchy goes flat, and the user has to parse it. At the perception level, hierarchy is binary: an element is either *clearly* primary or it is not. Marginal differences read as noise.

## 2. First principles

There are seven principles. Each is a positive claim, and each has a concrete failure that violates it. Read the principle, then read the anti-example. The anti-example is the test that shows the failure mode in the wild.

- Clarity: the user always knows what is happening and why. Anti: a confirmation modal that says "Are you sure?" without naming the action being confirmed. The user has to recall context the modal should have surfaced.

- Hierarchy: visual weight matches information weight. Anti: every CTA has the same prominence. Primary, secondary, and tertiary actions all render as the same filled button. That reads as flat noise, and the eye finds no entry point.

- Intent: every element earns its presence. Anti: decorative card borders that assert a grouping the layout already conveys. The border repeats work the whitespace already does, so it taxes attention without adding signal.

- Coherence: the surface holds together as one artifact. Anti: a post-minimalist hero, a neo-brutalist pricing table, and a glassmorphic footer on one page. Three paradigms look like three teams, not eclecticism.

- Restraint: every removed element earns its absence. Anti: filling whitespace with a stock illustration "because it looked empty." The empty space was a negative shape carrying hierarchy, and the illustration collapsed it.

- Generosity: the design serves the user, not the team. Anti: a settings panel whose taxonomy mirrors the engineering org chart (Auth team, Billing team, Infra team). The user has to reverse-engineer the org to find the toggle they need.

- Honesty: the surface tells the truth about state. Anti: a fake-progress spinner that runs for 4 seconds on a 500ms request, or a "saving…" indicator that finishes before the network round trip. Both misreport what the system is doing and erode the trust the next interaction depends on.

The seven overlap and reinforce each other. Clarity without hierarchy makes a flat document. Hierarchy without restraint is shouting. Restraint without generosity is austerity for the designer's sake. Apply the list as one overall judgment, not as a checklist.

When two principles collide on one decision, generosity and honesty win. Decorative hierarchy is forgiven. Dishonesty about state is not.

## 3. Anchor philosophies

The canonical reading list. Read these before you improvise.

- 10 principles of good design: innovative, useful, aesthetic, understandable, unobtrusive, honest, long-lasting, thorough down to the last detail, environmentally friendly, as little design as possible. Anchor product: the Braun T1000 radio. Every dial has a function, every surface has a reason, and no element is decorative.

- *Laws of Simplicity* (MIT Press, 2006): ten laws: reduce, organize, time, learn, differences, context, emotion, trust, failure, the one. The operating frame is *subtract the obvious, add the meaningful*. Reduction is concentration, not absence.

- Atomic design and the Pattern Lab philosophy: components are atoms, molecules, and organisms. Design systems are care expressed at scale. That frame makes restraint an institutional discipline, not a single-surface habit.

- *"Design that gives a damn"*: the personal-investment lens. Surfaces that feel alive are surfaces somebody fought for. Anonymous design ships anonymous product.

These four form the readable canon. The principles source supplies the principles, and the operations source supplies the operations. Full author mapping lives outside this file. Sections 4 and 6 apply the canon.

The canon is small on purpose. A longer reading list buys breadth at the cost of internalization. These four are short enough to re-read in an afternoon and rich enough to argue with for a career.

## 4. Restraint as positive practice

Subtraction is craft, not laziness. A removed element earns its absence the same way a kept element earns its place: by serving the surface goal.

The operating rule is **ONE intentional moment per surface.** Each surface gets one *thing* that draws the eye: a hero illustration, a typographic accent, or a single saturation spike in an otherwise neutral palette. Everything else earns its weight by *not* competing for that attention. Two intentional moments halve the impact of each. Three reads as a portfolio.

Counter-example, executed well: Stripe's docs use one accent (the indigo CTA) and one type accent (Tiempos for headlines, paired with a neutral sans for body). Everything else is structural: grid, type scale, whitespace. The result reads as confident, not sparse, because what remains was chosen.

A second case is the hover state in Things 3. The single intentional moment is the inline yellow check-circle that fades in on hover. The row itself does not change background, weight, or position. One affordance appears exactly when needed, in a color the rest of the surface does not use. The restraint is what makes the affordance carry.

Restraint is also the cheapest form of accessibility. Fewer competing signals mean less cognitive load, which lets a wider band of users navigate the surface without effort.

The default is lopsided. Adding an element needs no defense, and removing one needs a reason. Flip that. Every addition must defend its presence, and absence is the default.

## 5. Anti-pastiche

Do not copy a style without its philosophy. Understand WHY before WHAT. Each taste anchor below answered a constraint. Copying the answer without the constraint produces hollow imitation.

- Linear's restraint is *velocity-driven*. A team that uses Linear all day pays a tax on every redundant pixel, so density and minimalism compound. Lift the look without the velocity, and you get a sparse marketing site, not a tool.

- Read.cv's neo-brutalism is *anti-LinkedIn*. Coarse type and harsh borders say "this is not a corporate platform." Put that visual language on a corporate platform and the register inverts. The brutalism becomes costume.

- Things 3's yellow accent is *native macOS*. The platform supplies it, so it was never a choice. Import the yellow into a web app and you strip the inheritance. What remains is an arbitrary color.

- Rosé Pine's palette is *muted-warm by mathematical intent*. Its OKLCH lightness band is narrow on purpose. Eyedrop the hex values without that lightness discipline, and the swatches stop holding together.

Pasting the look without the *register* produces hollow imitation. The exemplars in `references/anti-slop.md` are evidence. This file explains how to read them.

The diagnostic: if a design's rationale collapses to "it looks like Linear", the design has no rationale. Name the constraint that made Linear *choose* its look, or pick a different exemplar whose constraint matches the surface at hand.

## 6. Taste built from looking

Taste is opinion built from looking. It is not innate, and no single source teaches it. Train your eye on Linear, Stripe, Things 3, Read.cv, Rosé Pine, and Anthropic. Treat them as *evidence* that restraint compounds across surfaces, runtimes, and decades, not as templates to copy.

Each exemplar does the same job under different constraints. It subtracts the obvious, surfaces the meaningful, commits to one intentional moment, and refuses to hide thin content behind decoration. Read them in parallel, not one at a time, and the judgment builds.

Judgment lets a designer reject a direction before they can say why. The explanation comes later, when the surface is read aloud against the exemplars and the difference is named. Until then, the rejection is a hunch. With the explanation, it is a critique.

Judgment compounds slowly. A year of studying one exemplar a week, naming what works and what does not, builds more taste than a weekend of Pinterest scrolling. Looking with intent is the input. Judgment is the output.

For the extracted OKLCH values and type stacks per exemplar, see `references/anti-slop.md` §4 taste anchors. That file holds the concrete tokens. This file holds the way of reading them.

Looking is the practice. Naming what you saw is the discipline.
