---
name: "Seedcraft Codex: laws, lifecycle and schemas"
description: "Use when you need exact rules, schemas or save specs while building."
---
Part of the Seedcraft family — start with `seedcraft` for the overview.

![cover](assets/cover.png)

## Principles and laws
| Rule | Do | Don't |
|---|---|---|
| P1 Seed Architecture | Keep original intent; append iterations. | Rewrite intent to fit the latest build. |
| P2 Recursive Intelligence | Observe a stall, generate two timings, test one, measure, and repeat. | Rewrite whole systems without measurements. |
| P3 Collective Intelligence | Compare player requests (Community Voice) with stalls and repeat visits (Behavioral Intelligence). | Decide from votes or telemetry alone. |
| P4 Evolution Through Augmentation | Preserve → enhance → connect → expand; retire only with compelling evidence. | Begin by rewriting everything. |
| P5 Human Agency | Ask the owner to approve a prepared release. | Publish or spend automatically. |
| P6 Truth Before Confidence | Report "headless passed; human playtest pending." | Call green unit tests finished. |
| L1 Creation Begins With a Seed | Register "finding a hidden pond feels delightful" before building ponds. | Build five ponds, then invent a reason. |
| L2 Intelligence Exists to Improve Capability | Have AI suggest jump timings; a named person decides. | Merge generated changes without a reviewer. |
| L3 The Community Is Part of the Learning System | Move a lever misused by players and simulated inhabitants. | Ignore collected feedback. |
| L4 Evidence Matters | Ship a change after 8 of 10 testers succeed. | Rely on the builder's gut feeling. |
| L5 Enhance Before Replacing | Add weather to an existing garden system. | Replace inventory and invalidate old items. |
| L6 Change Must Be Understandable | Log "dash cooldown 2 s → 1.5 s; testers stalled." | Commit unrelated changes as "updates." |
| L7 Experiment Safely | Test crafting behind a flag using copied saves. | Experiment on live player saves. |
| L8 Protect the Whole | Recolor the HUD through visual settings. | Let UI changes alter progression. |
| L9 Failure Must Teach | Record why a pruned stealth idea lost testers. | Delete a failed branch without a record. |
| L10 Growth Must Remain Reversible Where Possible | Migrate a copy and retain the original save. | Convert all saves in place. |
| L11 Players Are Participants, Not Data Points | Exchange retired collectibles for keepsakes. | Erase earned rewards or collect data without consent. |
| L12 The Future Remains Open | Load new plant types from data files. | Hardcode every plant in one conditional chain. |

## Lifecycle gates
Never skip Evaluation; failed checks return to the previous stage.
```mermaid
flowchart LR
  Seed --> Cultivation --> Prototype --> Evaluation --> Integration --> Evolution --> Branching
  Branching -->|child Seed| Seed
  Evaluation -->|fail| Prototype
```

| Stage | Entry | Exit |
|---|---|---|
| Seed | Approved idea. | Unique ID and intent in both registries. |
| Cultivation | Registered Seed. | Constraints, dependencies, guardrails, success criteria. |
| Prototype | Plan complete. | Thinnest vertical slice runs end to end. |
| Evaluation | Runnable prototype. | Automated and human/team tests recorded; winner selected. |
| Integration | Winning variation. | Integrated through layer interfaces; old saves and regressions pass. |
| Evolution | Integrated Seed. | Usage-driven improvements verified; repeat. |
| Branching | Discovery worth a new Seed. | Approved child starts at Seed; parent intent unchanged. |

## Seed Registry
Keep `SeedRegistry` (`{"seeds":[...]}`) synchronized with root `SEED-REGISTRY.md`. Fields are required except `history`.
| Field | Type | Validation |
|---|---|---|
| `id` | string | Unique; never reused. |
| `name`, `original_intent` | string | Intent is one immutable sentence. |
| `stage` | enum string | Lowercase name of any lifecycle stage above. |
| `parent_id` | string or null | Existing ID or null for roots; no cycles. |
| `dependencies` | string[] | Existing Seed IDs; may be empty. |
| `experiments` | object[] | Append-only. Each object: `id`, `hypothesis`, `evidence`, `lesson` (strings); `outcome` enum `kept`, `pruned`, `inconclusive`. Pruned entries require a lesson. |
| `history` | object[] | Append-only design, iterations, decisions, outcomes: `date` (ISO string), `note` (string). |

```json
{"id":"SEED-02","name":"Shared garden","original_intent":"Caring for a garden together should feel rewarding.","stage":"evaluation","parent_id":"SEED-01","dependencies":["SEED-01"],"experiments":[{"id":"EXP-001","hypothesis":"Watering together grows flowers faster.","outcome":"kept","evidence":"4 of 5 testers watered together.","lesson":"Keep cooperative watering."}]}
```
Only the owner or designer approves new Seeds.

## Layer contracts
```mermaid
flowchart TD
  C["5 Community & Symbiosis"] -->|filtered requests| D["2 Domain / Gameplay"]
  I["4 Intelligence"] -->|approved proposals| D
  D -->|apply_action| W["3 World / Environment"]
  D -->|read_input, on_tick| R["1 Core Runtime"]
  W -->|simulate| R
  D -->|save, load| P["6 Persistence & Observability"]
  W -->|save, load| P
  P -->|snapshots, logs| I
  C -->|save, load| P
```

Cross-layer calls use these interfaces; upward messages use events.
| Layer | Contract |
|---|---|
| 1 Core Runtime | `on_tick(dt)`, `read_input()`, `load_resource(key)`, `play_audio(key)`: abstract input/resources; no gameplay rules. |
| 2 Domain / Gameplay | `apply_action(actor, action)` returns acceptance/events; `get_state()` is read-only. Owns mechanics/progression. |
| 3 World / Environment | `emit_event(event)`, `query_region(id)`, `simulate(dt)`. Active → Nearby → Distant → Dormant → Reactivated; reactivation preserves outcomes across elapsed time. |
| 4 Intelligence | `get_seed(id)`, `append_experiment(id, experiment)`, `recall(query, type)`. Separate personal, agent, and world memories; treat player claims as reports. AI only proposes changes. |
| 5 Community & Symbiosis | `submit_feedback(user, text)`, `vote(user, proposal)`, `render_content(id)`. Filter every free-text user contribution before display. |
| 6 Persistence & Observability | `save(slot, state)`, `load(slot)`, `log(event, data)`. Use plain versioned snapshots; return errors, never partial state; exclude personal data from logs. |

Expose visual, HUD, pacing, and audio tuning without coupling it to saves.

## Atomic saves
```mermaid
flowchart TD
  A[Acquire lock] --> B[Write temp file and flush]
  B --> C{Readback valid?}
  C -->|no| X[Discard temp; release lock]
  C -->|yes| D[Back up valid live save to .bak]
  D --> E[Rename temp over live save]
  E --> F[Release lock]
```

- **Envelope:** `{"schema_version":2,"world_seed":12345,"data":{},"checksum":"..."}`. SHA-256 of sorted-key UTF-8 JSON, excluding `checksum`. Persist deterministic seeds for reproducible generation and replays.
- **Lock:** Use an exclusive OS lock on a separate per-slot lock file for reads/writes/migrations/recovery. Contending writers time out; process death releases it.
- **Write:** Validate, write unique same-directory `.tmp`, flush to disk, read back, and verify schema/checksum. On failure, discard it; preserve the live save.
- **Rotate:** Atomically shift optional older backups to `.bak.2`, `.bak.3` (oldest first), then copy the valid live save through a flushed temp file renamed onto `.bak`. Never back up a corrupt save over a good one. Pin pre-upgrade backups outside rotation.
- **Commit:** Atomically rename `.tmp` over the live save on the same filesystem, without deleting it first; flush the directory where supported.
- **Recover:** If the live save is missing/invalid, atomically restore the newest valid backup and warn. If none validate, stop; don't create a fresh save.
- **Migrate:** Apply pure, repeatable steps (v1→v2→v3); add defaults, preserve unknown fields/earned progress, validate, write. Reject newer versions unchanged.
- **Tests:** Isolate test saves; back up real local saves before tests and restore afterward, even on failure.
