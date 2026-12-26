# Shape signals: triage aid for routing

Shape triage signals for `simplify`. A signal suggests where to look and which owner probably fits; the owning skill decides using its own contract.

## How to use these signals

Match what you see in and around the change against the list below, then confirm the level from callers, boundaries, and dependency edges before cutting or dispatching. Never treat a signal as a finding on its own.

## The signals and their likely owners

- Redundant state (mirrored variables, effects that could be direct calls): `simplify` (module interior) when it spans a module interior; `minimalism-driven` when it is an addition still taking shape.
- Parameter sprawl (functions gaining parameters instead of generalizing): `minimalism-driven` at authoring time, `simplify` (module interior) once the sprawl is established structure.
- Copy-paste blocks with slight variation: `simplify` (module interior), folded into the general case.
- Leaky abstractions (internals exposed across a respected boundary): `simplify` (module interior) for a single module; `architecture-simplification` when the boundary itself is misplaced and the layout must move on an explicit human ask.
- Stringly-typed code (raw strings where a constant, enum, or closed type exists nearby): `simplify` (module interior).
- Redundant structural nesting (containers adding nothing over a single child): `simplify` (module interior); leave any wrapper whose purpose is unconfirmed rather than flattening on a guess.
- Nested conditionals three or more deep: `simplify` (module interior), reshaped into guards, early returns, or a lookup.
- Comments explaining what the code does: `no-comments`, relocating the knowledge before removing the comment. Comments explaining why (hidden constraints, subtle invariants, workarounds) are never signals.
- Dead code, unused imports, unused exports: `simplify` (module interior) inside one artifact class; `guillotine` when the dead weight spans artifact classes; `refactor-break-compat` when the dead surface is consumer-facing and needs a confirmed demolition.

## What never counts

Safety checks are not signals: input validation at trust boundaries, error handling that prevents data loss, security checks, and accessibility affordances stay even when they look like ceremony. Fewer lines is not the goal; faster comprehension with contracts intact is.
