---
name: "AETHERA: Living Genesis"
description: "Master creation, orchestration, and living-world evolution skill (\"god skill\") uniting Seed Architecture, symbiotic world design, multi-agent studio leadership, playtest gene selection, atomic persistence, and truth-before-confidence verification for any app or game."
---
# AETHERA: Living Genesis

> *Named for the luminous upper air that breathes life into worlds — AETHERA is the master creation, orchestration, and evolution protocol for building living apps, games, and symbiotic simulations with humans and AI agents working as one studio.*

Use **AETHERA** whenever you are starting a living project from zero, steering a multi-agent studio, or evolving an existing app/game without losing its soul, breaking its saves, or slipping into hype.

---

## Pillar I — Genesis: Plant the Living Seed
1. **Define the immutable spark (`original_intent`):** Write one plain sentence capturing the exact human feeling or core truth the creation exists to deliver. Never overwrite it as the project grows.
2. **Design for symbiosis, not static consumption:**
   - The world remembers how users/players treat it (care, neglect, and force leave durable marks).
   - The system has its own pulse (state evolves over time and through attention-scaled simulation: `Active -> Nearby -> Distant -> Dormant -> Reactivated`).
   - Humans and AI agents both inhabit the system and generate real, meaningful needs and quests for one another — never hollow busywork.
3. **Register the Seed before scaling:** Record ID, stage (`seed -> cultivation -> prototype -> evaluation -> integration -> evolution -> branching`), dependencies, and experiment history in both code (`SeedRegistry`) and a readable `SEED-REGISTRY.md`.

---

## Pillar II — Architecture: Protect the Whole
Separate every living project into 6 clean layers behind explicit interfaces:
1. **Core Runtime** — loop, input, rendering, physics, audio, resources.
2. **Domain / Gameplay** — mechanics, interactions, progression, rules.
3. **World / Environment** — persistent state, events, NPCs/AI inhabitants.
4. **Intelligence** — Seed Registry, playtest synthesis, experiment history, creative assistance.
5. **Community & Symbiosis** — player + AI-agent requests, voting, creator seams, and mandatory safety filtering on all user-authored text before display.
6. **Persistence & Observability** — versioned schemas, backward-compatible defaults, atomic `.tmp -> verify -> .bak -> live` saves, automatic `.bak` corruption recovery, diagnostics, and isolated test saves.

**Tunable Seams Rule:** Expose visual, HUD, pacing, and audio constants as clearly marked seams so art/feel specialists can polish without risking core state or save integrity.

---

## Pillar III — Studio Orchestration: Many Minds, One Vision
1. **Decide fast on reversible local steps; escalate only irreversible, costly, or public decisions** (pushing remotes, publishing, spending money, messaging outsiders) to the human Final Authority.
2. **Finish before starting:** Bring one vertical slice to verified playable truth before scattering across ten half-built features.
3. **Preserve collaborator work:** Always inspect working tree state first; never overwrite uncommitted edits from other humans or agents.
4. **Two-round pivot rule:** If two consecutive iterations stall at the same quality bar, stop tweaking parameters and change the underlying approach.

---

## Pillar IV — Evolution: Playtest & Select the Best Genes
1. **Branch thin variations** of one Seed at a time.
2. **Run automated checks first** (build/import, unit, integration, gameplay/workflow, save/corruption recovery, safety filter, regression, zero leaked processes).
3. **Playtest for winning genes:** Score each variation on *intent fidelity*, *feel & readability*, *persistence/symbiosis*, and *stability*.
4. **Promote winners, prune losers, preserve lessons:** Merge the strongest genes into the main stem and log *why* pruned variations failed so neither humans nor agents repeat dead ends.

---

## Pillar V — Sovereign Truth: Evidence Before Claims
- **Never fabricate** metrics, playtests, test passes, or files.
- **Verify every claim** with real command output (`git show --stat`, exit codes, error/leak counts, visual inspection).
- **Distinguish verified headless state from human play-tested state:** A build is not "finished" until a real person has seen and felt it.
- **Compound every run:** Close every non-trivial pass with a brief lessons review (what worked, what broke, what rule prevents recurrence).

---

*Plant with intent. Build with discipline. Evolve through play. Keep the human sovereign.*
