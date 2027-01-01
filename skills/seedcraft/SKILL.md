---
name: "seedcraft"
description: "Use when designing, building, evolving, playtesting, or verifying any living app, game, or world with Seed Architecture, including multi-agent studio orchestration."
---
# Seedcraft

An engine-agnostic framework for living apps, games, and worlds that grow through experimentation without losing their identity, users' progress, or maintainability.

## 1. When to use and quick start
Use when starting from zero, steering humans and AI agents as one studio, or evolving an existing project.

- **New project:** register a Seed and build a thin vertical slice (3); set up layers and saves on day one (4).
- **Existing project:** anchor the Seed and run the playtest loop (5).
- **Team coordination:** orchestrate collaborators and report evidence (6).
- **Changing a stable system:** follow the evolution order and keep rollback available (7).

## 2. Principles and laws
### Six principles
1. **Seed Architecture:** Every significant feature, mechanic, world system, or capability starts as a Seed with an immutable `original_intent` and full history (initial design, iterations, decisions, dependencies, experiments, outcomes). Keep the original idea distinguishable from everything built on it.
2. **Recursive Intelligence:** Improve through `Observe -> Understand -> Generate possibilities -> Evaluate -> Experiment -> Measure -> Improve -> Repeat`. Keep iteration practical and measurable; never let it become uncontrolled autonomous rewriting.
3. **Collective Intelligence:** Compare **Community Voice** (direct feedback, proposals, playtest notes, community priorities) with **Behavioral Intelligence** (what users actually do, where they stall, what they return to) before deciding what to evolve.
4. **Evolution Through Augmentation:** Enhance existing systems before replacing anything; follow the order in section 7.
5. **Human Agency:** Intelligence and automation propose, test, verify, and surface evidence. Humans hold final authority over vision, public releases, breaking changes, and values.
6. **Truth Before Confidence:** Verify every claim with real tests, builds, and playtesting (see 6).

### Twelve laws
| # | Law | Rule |
|---|---|---|
| 1 | Creation Begins With a Seed | Register every core idea with a unique ID and immutable `original_intent` before scaling. |
| 2 | Intelligence Exists to Improve Capability | Use AI and tooling to sharpen human craft and find better options, not to replace accountability. |
| 3 | The Community Is Part of the Learning System | Players, users, and AI inhabitants of living simulations shape evolution through feedback and behavior. |
| 4 | Evidence Matters | Base decisions on measured tests, telemetry, and playtest observations. |
| 5 | Enhance Before Replacing | Augment working systems and keep backward compatibility before rewriting. |
| 6 | Change Must Be Understandable | Every evolution step leaves clear diffs, changelog notes, and human-readable rationale. |
| 7 | Experiment Safely | Isolate risky variations on branches or feature flags; never jeopardize stable user data. |
| 8 | Protect the Whole | A change in one layer must never silently corrupt another (e.g., UI or world generation breaking persistence or progression). |
| 9 | Failure Must Teach | Log every failed or pruned experiment and why it failed, so no one repeats dead ends. |
| 10 | Growth Must Remain Reversible Where Possible | Favor atomic writes, versioned migrations, `.bak` recovery, and clean rollback paths. |
| 11 | Players Are Participants, Not Data Points | Respect trust, privacy, accessibility, and agency; never manipulate users or invalidate earned history. |
| 12 | The Future Remains Open | Design seams, interfaces, and data formats so future creators can branch in unexpected directions. |

## 3. Seed lifecycle and registry schema
Move every Seed explicitly through these stages; never skip Evaluation:
1. **Seed:** Capture the spark, a unique ID, and `original_intent`: one plain sentence naming the human feeling or core truth to deliver.
2. **Cultivation:** Clarify constraints, dependencies, non-regression guardrails, and success criteria.
3. **Prototype:** Build the thinnest runnable vertical slice or interactive experiment.
4. **Evaluation:** Test technically and playtest with humans or the team (see 5).
5. **Integration:** Wire the winning variation into the main application or world with clean seams and persistent state.
6. **Evolution:** Iterate on real usage, refine rough edges, and deepen connections to other Seeds.
7. **Branching:** Spawn child Seeds from discoveries without mutating the parent's original intent. Each child starts the cycle again.

Store a persistent `SeedRegistry` in code (runtime/save data) and a human-readable `SEED-REGISTRY.md` in the project root:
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
- `original_intent` is immutable once planted.
- Never auto-plant speculative future features before the user or designer approves them.
- Keep a `lesson` in `experiments` for every pruned variation.

## 4. Architecture layers and atomic persistence
Separate six layers behind explicit interfaces so each can evolve independently:
1. **Core Runtime:** Loop, input, rendering, physics, audio, scene/resource management.
2. **Domain / Gameplay:** Entities, actions, mechanics, interactions, rules, progression.
3. **World / Environment:** Persistent world state, events, NPCs/agents, terrain/context, and attention-based simulation (below).
4. **Intelligence:** Seed Registry, knowledge retrieval, experiment tracking, feedback synthesis, AI creative and playtest assistance.
5. **Community & Symbiosis:** User feedback, voting, creator tools, moderation, and safety filters. Filter all free-text user-generated content before display.
6. **Persistence & Observability:** Saves (below), diagnostics, telemetry, performance and error logs.

**Design for symbiosis, not static consumption.**
- The world remembers how users treat it; care, neglect, and force leave durable marks.
- State has its own pulse, evolving over time through `Active -> Nearby -> Distant -> Dormant -> Reactivated` simulation, which saves compute while preserving outcomes.
- Humans and AI agents both inhabit the system and generate real, meaningful needs and quests for one another, never hollow busywork.

**Tunable seams:** Expose visual, HUD, pacing, and audio constants as clearly marked seams so art and feel collaborators can polish them without touching core state or saves.

**Save integrity:**
- Version the schema with `schema_version`; give backward-compatible defaults to keys missing from older saves.
- Write atomically: write to `.tmp` -> verify readback -> rotate existing save to `.bak` -> rename `.tmp` to live save.
- If the primary save is missing or corrupted, recover automatically from `.bak` and log a clear warning.
- Use deterministic seeds wherever reproducible generation, replayable bugs, or shared world references matter.
- Automated tests must back up any real local user save before running and restore it afterward.

## 5. Playtest and gene-selection loop
### Anchor the Seed
1. Read the project's Seed Registry, build log, and handoff notes before changing anything.
2. Confirm the Seed's `original_intent` and current lifecycle stage.
3. Check for uncommitted collaborator work and preserve it (see 6).

### Build or branch a thin playable experiment
1. Create 1–3 small, reversible variations of a single Seed, each focused on one mechanic, pacing rule, interaction timing, layout, or cue feel.
2. Apply the tunable seams and save rules in section 4.

### Verify headless first
Run the engine build and headless import, all automated test scripts, and a short headless scene boot check with a timeout guard. Cover these 9 tiers as applicable (tier 8 comes after the automated checks):
1. Unit tests
2. Integration tests
3. Gameplay / workflow tests
4. Performance tests
5. Save compatibility and corruption-recovery tests
6. Security, input-filter, and safety-filter tests
7. Accessibility checks
8. Human playtesting
9. Regression tests

Require exit code 0, zero script/parse errors, zero memory/object leaks, and zero stray engine processes.

### Playtest and select
Score each variation:
- **Intent fidelity:** Does it honor `original_intent`?
- **Feel and readability:** Is it clear, responsive, and emotionally resonant without clutter?
- **Symbiosis and persistence:** Does the world remember what happened and respond meaningfully?
- **Stability:** Do saves, reloads, and edge cases hold cleanly?

Record outcomes in the Seed Registry and build log. Merge the strongest mechanics ("best genes") into the main stem and branch the next iteration from them. Prune weaker variations and log why they failed. Commit verified local progress cleanly; get human sign-off per section 6 before pushing remotes or shipping.

## 6. Multi-agent orchestration and truth before confidence
- **Decide fast** on reversible local steps. Escalate irreversible, breaking, costly, or public decisions to the human Final Authority: pushing to shared remotes, publishing, spending money, messaging outsiders.
- **Finish before starting:** Bring one vertical slice to verified playable truth before scattering effort across half-built features.
- **Preserve collaborator work:** Always inspect the working tree first; never overwrite uncommitted edits from other humans or agents.
- **Two-round pivot:** If two consecutive iterations stall at the same quality bar, stop tweaking parameters and change the underlying approach.
- **Truth:** Never fabricate metrics, playtests, test passes, or files. Verify every claim with real command output (`git show --stat`, exit codes, error/leak counts, visual inspection).
- **Separate statuses:** Distinguish verified headless state from human play-tested state. A build is not finished until a real person has seen and felt it.
- **Compound every run:** Close every non-trivial pass with a brief review: what worked, what broke, and what rule prevents recurrence.

## 7. Safe reversible evolution
Evolve in this order:
1. Preserve what works.
2. Enhance existing capabilities.
3. Connect previously isolated systems.
4. Expand possibilities.
5. Retire or replace a component only when compelling evidence shows preservation causes more harm than benefit.

Isolate experiments, prepare rollback paths and versioned data migrations before changing stable systems, and rerun regression tests afterward.
