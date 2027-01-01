---
name: "Seed Upgrade: reinvent an old seed"
description: "Use when reinventing an old prototype, shipped project, abandoned experiment, or outdated skill or document to meet the current Seedcraft standard."
---
Part of the Seedcraft family — start with `seedcraft` for the overview.

![cover](assets/cover.png)

Preserve what made the old Seed valuable while rebuilding it to current standards. Use **Seedcraft Codex** as the audit standard.

## Roles
One person can cover several roles on a small upgrade; another person should verify the result when possible.
- **Coordinator:** Owns scope, sequence, and the final report. Finishes one verified slice before starting another.
- **Researcher:** Inventories the original, its history, and user feedback.
- **Builder:** Implements migrations and one slice at a time in an isolated branch.
- **Verifier:** Independently runs checks, playtests, and comparisons; reports defects to the builder.
- **Human owner:** Decides vision changes, retiring valued features, breaking changes, and public releases.
Give each worker separate files or branches. Decide reversible local steps quickly; escalate irreversible, costly, or public ones.

## Flow
```mermaid
flowchart LR
  A[Snapshot] --> B[Audit gaps] --> C[Extract genes] --> D[Plan migration]
  D --> E[Rebuild slices] --> F[Playtest] --> G[Compare]
  G -->|gaps| E
  G -->|approved| H[Ship behind switch]
  H --> I[Record lessons]
```

## 1. Inventory and snapshot
Inspect the working tree for uncommitted collaborator work and preserve it. List code or content, assets, dependencies, entry points, saves and data formats, users, known bugs, and licenses. Record current behavior with a run, tests, or a baseline task.
Create a version-control tag or dated backup, plus a separate copy of uncommitted files and real data. Verify the backup restores. Never destroy or overwrite the original; work on a new branch or copy.

## 2. Audit
Find the immutable `original_intent`; if none exists, recover it from evidence and have the owner confirm it. Register or update the Seed without replacing its original intent.
Check all 12 laws, the registry schema, six layers, and save specification. Adapt inapplicable checks to skills and documents, such as checking references instead of saves.
```text
| Requirement | Current state and evidence | Gap | Severity | Proposed fix |
|---|---|---|---|---|
| L10 Reversible growth | Saves overwrite directly | No backup | High | Add atomic saves |
```
Agree on the target before rebuilding: what the upgraded Seed must do, and the locked visual target if visuals change.

## 3. Extract and choose genes
Review what users return to, distinctive strengths, useful content, and past failed experiments. Treat care, neglect, and force recorded by a living world as inherited history to preserve.
Decide for each gene:
- **Keep:** Works and still serves the intent. Carry it over with its tests.
- **Rewrite:** Valuable but poorly implemented or incompatible. Keep the behavior; improve the implementation.
- **Retire:** Harmful, unused, or redundant, with evidence. Remove only from the new version and log why.
Follow the upgrade order: preserve, enhance, connect, expand, and only then retire. Don't revive speculative features without owner approval.

## 4. Plan migration and rollback
Write a mapping from every old field, format, or reference to its new equivalent. Build repeatable migrations with defaults for missing data; preserve earned progress and unknown fields. Test migrations on copies, including corrupt and missing data.
Define the rollback trigger and procedure before changing anything. Keep the original data backup. If the new version writes incompatible data, keep the two versions' writes separate or provide a reverse conversion so rollback doesn't lose new progress.
For skills and documents, map incoming links, references, and dependent workflows.

## 5. Rebuild in small slices
Start with a thin end-to-end slice. Separate layers, and expose visual, HUD, pacing, and audio settings as tuning seams. Each slice gets its own commit, tests, and changelog note explaining why it changed. Verify files with `git show --stat` and exit codes. If two rounds stall at the same score, change the approach.

## 6. Playtest and compare
Run `seed-playtest-and-gene-selection` on the upgraded Seed. For skills or documents, have another agent follow the new version on a real task. Check filtering if the Seed displays user-generated content.
Put old and new side by side against the agreed target, using the same inputs, saves, route, and, for visuals, camera view and lighting. Record scores, retained genes, regressions, and remaining gaps.

## 7. Ship and record
After owner approval, release behind an off-by-default feature flag, or retain the previous version for immediate switching. For documents, keep the previous file and point dependents to the new one only after checks pass. Roll out to a small group, monitor errors and feedback, and rehearse rollback before widening access.
Update the Seed Registry, build log, and handoff notes. Record what worked, what broke, and one rule to prevent recurrence. Remove the switch only with owner approval; keep the original snapshot.

## Truth before confidence
Every completion claim cites real evidence: commits, test output, error and leak counts, or visual captures. Never fabricate results. Label each result as verified headless, human playtested, or untested. An upgrade is finished only after a person has used it.

## Worked example
An old garden prototype saves progress as plain JSON and loses it when interrupted. The team tags the original and copies its saves. Its best gene is that neglected plants visibly wilt, so that behavior is kept. Saving is rewritten as atomic, versioned storage, and an unused timer is retired. The migration converts each old plant count into a plant record on a copy, and a test confirms rollback restores the old save. The team rebuilds the garden one bed at a time, playtests it, and compares both versions using the same garden. The new garden launches behind a flag, with the wilt behavior and migration tests recorded in the registry.
