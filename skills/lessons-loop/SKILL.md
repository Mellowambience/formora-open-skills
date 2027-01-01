---
name: lessons-loop
description: >-
  Use at the start and end of any non-trivial task (build, art pass, research,
  ops change) so every agent improves: read the shared lessons playbook before
  starting, and log a 3-line review after finishing or failing.
---
# Lessons loop

Shared playbook: `<shared-team-storage>/LESSONS.md` if your team has shared storage, otherwise `<project-root>/LESSONS.md`. Each team may name its own path in its routine or profile; keep one file per team.

## Before a task
1. Open the playbook and skim the rules tagged with this task's area (e.g. `[build]`, `[art]`, `[research]`, `[ops]`, `[comms]`).
2. Apply every matching rule. If a rule conflicts with the user's explicit instruction, follow the user and note the conflict.

## After a task (success or failure)
Append one entry, 3 lines max:
```
## YYYY-MM-DD [area] <task in 5 words> (agent name)
- What broke / what worked better than expected:
- Root cause:
- RULE: <one imperative, checkable sentence>
```
Only add a RULE when it would have prevented a real mistake or saved real time. No rule for one-off flukes.

## Stall rule (always on)
If two consecutive iterations score the same on the same quality check, stop tweaking and change the approach (tooling, source assets, or method), then log why.

## Weekly prune (owner runs it)
- Keep rules that prevented a repeat this week.
- Merge duplicates; delete rules nobody hit in 4 weeks or that turned out wrong.
- Keep the playbook under ~60 rules so it stays readable.

## Verification habits worth seeding
- Verify claims before reporting them (e.g. a commit actually contains the files; a copy landed in the intended folder).
- Report honest scores and gaps; never round up.
