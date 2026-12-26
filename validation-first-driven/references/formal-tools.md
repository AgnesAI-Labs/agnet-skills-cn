# Formal specification tools

**Grounded: 2026-12-22**

| Tool | Strength | Use when | Status |
|------|----------|----------|---------------|
| Quint 0.35.x | TLA+-inspired typed specification language with a built-in simulator and REPL | Distributed protocols, consensus | Production (Aztec governance verified Aug 2025) |
| TLA+ | Temporal logic, exhaustive state exploration | Concurrent algorithms, deployment coordination | Mature, Hillel Wayne's teaching resources |
| Alloy 6.2.x | Relational logic, SAT solving | Domain modeling, "graph-like" problems | Mature, lower learning curve than TLA+ |
| XState 5.33.x | Actor-centric, visual editor (Stately Studio) | UI state machines, workflows, React/Vue/Svelte | Production, mature ecosystem |

## Practical guidance

- Quint: Modern syntax (TypeScript-like) with built-in simulation and REPL runs; simulation exercises finite traces, while `quint verify` passes invariants and temporal properties to a TLA+ model checker. Apalache is the default and checks only up to `--max-steps`; `--backend tlc` selects TLC, which explores a finite state space exhaustively. In 0.35 and later, `--backend veil` selects Veil, which is built on Lean and is not a TLA+ checker. Its compiled model checker also explores every reachable state, but it does not run on Windows. Preferred for teams new to formal methods.
- TLA+: Standard for distributed systems verification (AWS, Azure). Steep learning curve, but the strongest option for temporal properties.
- Alloy 6: Best for domain modeling and constraint satisfaction. Lightweight: specs can be written in hours, not weeks.
- XState v5: Not formal verification, but provides visual state machine editing + runtime guards. Actor model enables concurrent state management. Integrates with React, Vue, Svelte.
