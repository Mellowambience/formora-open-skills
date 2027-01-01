---
name: "Seedcraft: The Seed Architecture Bible"
description: "Use when designing, architecting, evolving, or playtesting any living app, game, or world using Seed Architecture — covers the 6 principles, 12 foundational laws, 7-stage seed lifecycle, Seed Registry schema, 6 decoupled system layers, atomic save integrity, symbiotic playtesting and gene selection, and safe reversible evolution."
---
# Seedcraft: The Seed Architecture Bible

> *"A seed does not need to know what the tree will become. It needs the conditions to grow, the freedom to branch, and the intelligence to adapt."*

A complete, engine-agnostic framework for building **living apps, games, and worlds** that grow, learn, and evolve through structured experimentation without losing their identity, breaking existing users' progress, or drifting into unmaintainable chaos.

---

## 1. The 6 Founding Principles

1. **Seed Architecture** — Every significant feature, mechanic, world system, or product capability begins as a *Seed* with an immutable `original_intent` and full history (initial design, iterations, decisions, dependencies, experiments, outcomes). The original idea always remains distinguishable from everything built on top of it.
2. **Recursive Intelligence** — Improve continuously through an 8-step evidence loop:
   `Observe -> Understand -> Generate possibilities -> Evaluate -> Experiment -> Measure -> Improve -> Repeat`
   Keep recursive workflows practical and measurable — never confuse structured iteration with uncontrolled autonomous rewriting.
3. **Collective Intelligence** — Combine two signals:
   - **Community Voice:** direct feedback, proposals, playtest notes, and community priorities.
   - **Behavioral Intelligence:** what players/users actually do, where they stall, and what they return to.
   Compare what people *say* with what they *do* before deciding what to evolve.
4. **Evolution Through Augmentation** — Follow this order:
   1. Preserve what works.
   2. Enhance existing capabilities.
   3. Connect previously isolated systems.
   4. Expand possibilities.
   5. Retire or replace a component *only* when compelling evidence shows preservation causes more harm than benefit.
5. **Human Agency** — Intelligence and automation propose, test, verify, and surface evidence. Humans hold final authority over vision, public releases, breaking changes, and values.
6. **Truth Before Confidence** — Verify every claim with real tests, real builds, and real playtesting. Never call headless or unit checks "finished" when no human has experienced the result.

---

## 2. The 12 Foundational Laws

| # | Law | Operational Rule |
|---|---|---|
| **1** | **Creation Begins With a Seed** | Register every core idea with a unique ID and immutable `original_intent` before scaling it. |
| **2** | **Intelligence Exists to Improve Capability** | Use AI and tooling to sharpen human craft and discover better options, not to replace accountability. |
| **3** | **The Community Is Part of the Learning System** | Treat players/users (and AI inhabitants, in living simulations) as active participants whose feedback and behavior shape evolution. |
| **4** | **Evidence Matters** | Measure outcomes; keep decisions grounded in tests, telemetry, and playtest observations. |
| **5** | **Enhance Before Replacing** | Augment existing working systems and maintain backward compatibility before rewriting from scratch. |
| **6** | **Change Must Be Understandable** | Every evolution step leaves clear diffs, changelog notes, and human-readable rationale. |
| **7** | **Experiment Safely** | Isolate risky variations on branches or feature flags; never jeopardize stable user data. |
| **8** | **Protect the Whole** | Changes in one layer (e.g., world gen or UI) must never silently corrupt another (e.g., persistence or core progression). |
| **9** | **Failure Must Teach** | Log every failed or pruned experiment with *why* it failed so neither humans nor agents repeat dead ends. |
| **10** | **Growth Must Remain Reversible Where Possible** | Favor atomic writes, versioned migrations, `.bak` recovery, and clean rollback paths. |
| **11** | **Players Are Participants, Not Data Points** | Respect player trust, privacy, accessibility, and agency; never manipulate or invalidate earned history. |
| **12** | **The Future Remains Open** | Design seams, interfaces, and data formats so future creators and contributors can branch in unexpected directions. |

---

## 3. The 7-Stage Seed Lifecycle

Move every Seed explicitly through these stages — never skip Evaluation:

1. **Seed** — Capture the core spark, unique ID, and immutable `original_intent`.
2. **Cultivation** — Clarify constraints, dependencies, non-regression guardrails, and success criteria.
3. **Prototype** — Build the thinnest runnable vertical slice or interactive experiment.
4. **Evaluation** — Test technically *and* playtest with humans/team to score intent fidelity, feel, readability, and stability.
5. **Integration** — Wire the winning variation into the main application/world with clean seams and persistent state.
6. **Evolution** — Iterate on real usage, refine rough edges, and deepen connections to other Seeds.
7. **Branching** — Spawn new child Seeds from discoveries made during play or usage without mutating the parent Seed's original intent.

---

## 4. The Seed Registry Schema

Store a persistent `SeedRegistry` both in code (runtime/save data) and as a human-readable `SEED-REGISTRY.md` in the project root:

```json
{
  "id": "SEED-01",
  "name": "Short descriptive title",
  "original_intent": "Immutable sentence capturing why this Seed exists.",
  "stage": "seed | cultivation | prototype | evaluation | integration | evolution | branching",
  "parent_id": null,
  "dependencies": ["SEED-00"],
  "experiments": [
    {
      "id": "EXP-001",
      "hypothesis": "What we tested",
      "outcome": "kept | pruned | inconclusive",
      "evidence": "Playtest score, test output, or observed behavior",
      "lesson": "What to keep or never repeat (Law 9)"
    }
  ]
}
```

**Rules:**
- `original_intent` is **immutable** once planted.
- Never auto-plant speculative future features before the user/designer approves them.
- Every pruned variation still keeps its `lesson` entry in `experiments`.

---

## 5. The 6 Decoupled System Layers

Keep layers separated behind explicit interfaces so one layer can evolve without breaking the rest:

1. **Layer 1 — Core Runtime:** Loop, input, rendering, physics, audio, scene/resource management.
2. **Layer 2 — Domain / Gameplay Systems:** Core entities, actions, mechanics, interactions, progression.
3. **Layer 3 — World / Environment Systems:** Persistent world state, events, NPCs/agents, terrain/context, and **attention-based simulation** (`Active -> Nearby -> Distant -> Dormant -> Reactivated`) that preserves outcomes while saving compute.
4. **Layer 4 — Intelligence Systems:** Seed Registry, knowledge retrieval, experiment tracking, feedback synthesis, and AI creative/playtest assistance.
5. **Layer 5 — Community & Symbiosis Systems:** User/player feedback, voting, creator tools, moderation/safety filters (filter all free-text UGC before display), and symbiotic loops where human users and AI agents generate real shared needs and quests.
6. **Layer 6 — Persistence & Observability:** Versioned saves, safe migrations, atomic writes, `.bak` backup & corruption recovery, diagnostics, telemetry, and performance/error logs.

---

## 6. Playtesting & Gene Selection Loop

Use this loop to evolve every playable Seed like a living organism:

1. **Plant or branch** 1–3 small variations of a single Seed (e.g., pacing, interaction timing, layout, or cue feel), with visual/audio/HUD constants exposed as clean **tunable seams**.
2. **Verify automatically first** across the 9 test tiers as applicable:
   1. Unit tests
   2. Integration tests
   3. Gameplay / workflow tests
   4. Performance tests
   5. Save compatibility & corruption-recovery tests
   6. Security & input-filter tests
   7. Accessibility checks
   8. Human playtesting
   9. Regression tests
3. **Playtest for the "best genes":**
   - Score each variation on **intent fidelity**, **feel & readability**, **persistence/memory**, and **stability**.
   - **Select & merge** the strongest genes into the main stem.
   - **Prune** weaker branches while recording their Law 9 failure lessons in `SeedRegistry`.
4. **Preserve human authority:** Commit verified local progress cleanly; require explicit human sign-off before pushing to shared remotes, publishing, or spending money.

---

## 7. Persistence & Save Integrity Checklist

Every living app or game must protect user history from day one:
- **Versioned schema** (`schema_version`) with backward-compatible defaults for missing keys.
- **Atomic writes:** write to `.tmp` -> verify readback -> rotate existing save to `.bak` -> rename `.tmp` to live save.
- **Automatic recovery:** if the primary save is missing or corrupted, recover automatically from `.bak` and log a clear warning.
- **Deterministic seeds** wherever reproducible generation, replayable bugs, or shared world references matter.
- **Test isolation:** automated tests must back up and restore any real local user save before and after running.

---

## 8. The Unifying Cycle

```
SEED -> CULTIVATE -> PROTOTYPE -> EVALUATE -> INTEGRATE -> EVOLVE -> BRANCH -> SEED AGAIN
```

*Create. Connect. Learn. Evolve. One seed. Infinite possibilities.*
