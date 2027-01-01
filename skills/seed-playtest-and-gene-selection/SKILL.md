---
name: "Seed playtest and gene selection"
description: "Use when evolving, playtesting, and verifying a playable game Seed in Godot or another engine to select the strongest mechanics, log failed experiments, and avoid regressions."
---
# Seed Playtest & Gene Selection

Use this loop to evolve a game feature ("Seed") through real playtesting rather than guesswork.

## 1. Anchor the Seed
1. Read the project's Seed Registry, build log, and handoff notes before changing anything.
2. Confirm the Seed's immutable `original_intent` (the core player feeling or world truth it must protect) and its current lifecycle stage.
3. Check for uncommitted collaborator work and preserve it untouched.

## 2. Build or Branch a Thin Playable Experiment
1. Keep each variation small, reversible, and focused on one mechanic, pacing rule, or feel seam.
2. Mark visual, HUD, and audio tuning constants as clean seams so art/feel collaborators can polish them without touching core state logic.
3. Keep save files atomic with backup recovery, and ensure new state keys stay backward-compatible with older saves.

## 3. Verify Headless First
1. Run the engine's headless import, all automated test scripts, and a short headless scene boot check with a timeout guard.
2. Require exit code 0, zero script/parse errors, zero memory/object leaks, and zero stray engine processes left running.
3. Never claim a Seed is "finished" from headless checks alone — distinguish verified headless state from human play-tested state.

## 4. Playtest & Select the Best Genes
1. Evaluate each playable Seed across concrete criteria:
   - **Intent fidelity:** Does it honor the Seed's `original_intent`?
   - **Feel & readability:** Is the interaction clear, responsive, and emotionally resonant without clutter?
   - **Symbiosis & persistence:** Does the world remember what happened and respond meaningfully?
   - **Stability:** Do saves, reloads, and edge cases hold cleanly?
2. Record the outcome in the Seed Registry and build log:
   - **Keep / promote** the strongest mechanics ("best genes") and branch the next iteration from them.
   - **Prune** weaker variations while logging *why* they failed so the team never repeats dead ends.
3. Commit verified local progress cleanly, and hold final authority with the human owner before pushing remotes or shipping.
