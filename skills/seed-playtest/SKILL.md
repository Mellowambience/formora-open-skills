---
name: "Seed playtest and gene selection"
description: "Use when planning and running a playtest, checking a build with evidence, and deciding which features to keep, kill, or mutate."
---
Part of the Seedcraft family — start with `seedcraft` for the overview.

![cover](assets/cover.png)

Use **Seedcraft Codex** for save and registry rules. Put visual, HUD, pacing, and audio changes behind marked tuning seams.

## 1. Plan
Anchor the Seed first (see `seedcraft`), and read its failed experiments. Fill in this plan:
```text
Seed / commit / branch:
Hypothesis (one change):
Baseline and 1–3 variations:
Locked visual or experience target:
Tester and starting state:
Steps and success measures:
Guardrails and time limit:
```
Use the same starting state, world seed, and input sequence for each variation. Tell testers the goal, not the solution.

## 2. Run checks
Build, import, run tests, and boot the scene with a timeout. Require exit code 0 and no script/parse errors, leaks, or stray processes. Isolate test saves and restore any real saves afterward.
- **Footage:** Record a real play session on the target device with normal rendering. Watch the whole clip, including starts, transitions, and reloads; note defect timestamps.
- **Textures and visibility:** Check every visible object has its intended texture, material, and layers. Look for missing-texture colors, black silhouettes, hidden or floating objects, wrong facing, and overlapping HUD elements.
- **Rigs:** Check skin weights, joint gaps, detached limbs, flipped sides, and clipping during idle and action.
- **Motion:** Score characters and background separately, 1–5: 1 broken or frozen; 3 recognizable but stiff or popping; 5 fluid and alive. Count foot slides, snaps, jitter, and visible loop seams per 10 seconds. Compare the same motion across builds.
- **Audio:** If audio is present, run an audio classifier or inspect the full recording for unexpected coughs, speech, noise, and wrong genre. Listen for clipping, silence, and sync errors. Automated flags need a listening check.
- **Performance:** Measure frame rate on target hardware, not a software renderer.

## 3. Break tests
Run these on isolated data and the same build used for playtesting.
| Test | Pass condition |
|---|---|
| Corrupt saves: empty, truncated, invalid JSON, wrong checksum; corrupt both save and backup | Recovers valid backup with a warning; if both fail, reports an error and preserves files. |
| Interrupted save or migration | Killing the process leaves either the old or new valid state. |
| Concurrent writers: two processes write the same save | Locks serialize writes; no lost updates or mixed data. |
| Reload: save, quit, relaunch, copy to another location | Progress, world memory, and old-version saves load correctly. |
| Rapid toggles: press each toggle 20+ times quickly, during actions and transitions | Final state matches input; no duplicate events, stuck states, or combat-lock bypass. |
| Input and community safety | Invalid input is rejected; unsafe user text is filtered before display. |
| Accessibility and performance | Controls, text, and required accessibility options work; frame time stays within budget. |

## 4. Score
Score 1–5: 1 unusable, 3 adequate with clear flaws, 5 excellent. Attach footage timestamps or test output.
| Criterion | What to judge |
|---|---|
| Fun | Desire to repeat, responsiveness, emotional reward, and fidelity to original intent. |
| Clarity | Tester understands goals, actions, and feedback without help or clutter. |
| Looks vs locked target | Place side by side with the approved target; judge style, readability, and composition, not compliance with rules alone. |
| Stability | Saves, reloads, and edge cases hold. A crash or lost progress forces 1 and blocks promotion. |

Also score **symbiosis** 1–5 where relevant: does the world remember and meaningfully respond? Compare what testers say with what they actually do. Report headless and human-playtested status separately; mark unrun checks as untested and never invent results.

## 5. Select genes
Split variations into individual features; combine the best compatible ones.
```mermaid
flowchart TD
  A[Plan experiment] --> B[Build variations]
  B --> C[Check and playtest]
  C --> D[Score genes]
  D --> E{Decision}
  E -->|keep| F[Merge into main stem]
  E -->|kill| G[Log failure]
  E -->|mutate| H[Change and retest]
  F --> A
  G --> A
  H --> C
```

- **Keep:** Serves original intent, scores at least 3 on every applicable criterion, breaks no regression, and beats or matches the baseline. Merge only the winning gene and branch the next iteration from it.
- **Kill:** Contradicts the intent, has no observed benefit, or remains broken after mutation. Log it before removing.
- **Mutate:** Promising but unclear, or scores 2 on one aspect. Change one thing and retest. If evidence is insufficient, mark inconclusive rather than guessing.
- **Two-round pivot:** After two consecutive rounds at the same score on the same check, stop tweaking. Change the tool, source assets, or method, and log why.

## 6. Record failures
```json
{"id":"EXP-003","seed_id":"SEED-01","build":"commit","hypothesis":"Faster growth increases enjoyment","setup":"Same save and route","evidence":"Footage 00:42; fun 2/5","cause":"Planting lost its sense of care","lesson":"Do not shorten growth without preserving feedback","retry_if":"A new mechanic rewards waiting","outcome":"pruned"}
```
Copy each result into the Seed Registry and build log.

## 7. Guard regressions
Before merging, add a regression test for every fixed bug and keep baseline tests, old-save fixtures, and approved reference frames. Rerun the applicable test tiers from `seedcraft` after combining genes. Any lost feature, broken save, or new visual or motion defect blocks promotion. Revert or isolate the failing gene. Commit verified local progress and check `git show --stat`; get human approval before pushing to shared remotes or shipping.

## Godot notes
These steps work in any engine. In Godot 4, run `godot --headless --path . --import`, then test scripts with `--script`, and wrap commands in `timeout`; inspect logs because errors can occur despite exit code 0. Record with rendering enabled using Movie Maker (`--write-movie`, `--fixed-fps 30`); headless runs have no visual output. Rehearse input timelines at the same fixed frame rate. Check imported materials, `Skeleton3D` bones, and orphan nodes; direct tests to temporary files instead of real `user://` saves.
