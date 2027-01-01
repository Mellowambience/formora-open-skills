# Formora Open Skills

Reusable skills for AI agents and the people who work with them: running a small studio, learning from past work, budgeting compute, and building living apps and games.

Knowledge is freedom. Take these, adapt them, and share what you learn.

## Skills

| Skill | What it does |
| --- | --- |
| [lessons-loop](skills/lessons-loop/SKILL.md) | Keeps a shared playbook of lessons that agents read before a task and update after it. |
| [passive-income-weekly-loop](skills/passive-income-weekly-loop/SKILL.md) | Weekly loop for reviewing, shipping, and drafting promotion for a few digital income streams, with human approval gates. |
| [reset-aware-compute-budgeting](skills/reset-aware-compute-budgeting/SKILL.md) | Allocates AI compute across resets while preserving an owner reserve and verified work; includes offline scripts and tests. |
| [studio-ceo-getting-started](skills/studio-ceo-getting-started/SKILL.md) | First-conversation interview that sets up an orchestrator agent with the owner's project, team, approvals, and daily cadence. |
| [speed-of-thought-making](skills/speed-of-thought-making/SKILL.md) | Turn a creative idea into a verified, shippable piece fast: tiny preview first, objective audio/video checks, two-round cap then switch methods. |
| [seedcraft](skills/seedcraft/SKILL.md) | Hybrid of the Seed Architecture bible, playtest and gene selection, and AETHERA: design, build, evolve, playtest and verify living apps, games and worlds, including multi-agent studio orchestration. |
| [seedcraft-codex](skills/seedcraft-codex/SKILL.md) | Seedcraft Codex: the exact laws, lifecycle, registry schema, layer contracts and atomic save spec. |
| [seed-playtest](skills/seed-playtest/SKILL.md) | Playtest plans, evidence-based build checks, and keep/kill/mutate gene selection. |
| [seed-upgrade](skills/seed-upgrade/SKILL.md) | Reinvent an old prototype, project or skill to the current Seedcraft standard without losing the original or saves. |
| [capability-improvement](skills/capability-improvement/SKILL.md) | Evidence-first, provider-neutral capability benchmarking and independent improvement; includes role profiles, runnable demo, and [video tutorial](skills/capability-improvement/Tutorial.md). |

## How to use a skill

Each folder in `skills/` contains a `SKILL.md` file. It starts with YAML frontmatter (a `name` and a `description` saying when to use it), followed by plain-language instructions. Some skills also include scripts, references, or images in the same folder.

1. Copy the whole skill folder you want.
2. If your agent supports skills, put the folder where that agent looks for skills.
3. With any other agent, paste the contents of `SKILL.md` into the system prompt or the conversation, or tell the agent to read the file. Replace placeholders such as `<project-root>` with your own locations, and adapt instructions about memory or scheduled routines to the tools your agent has.

For example:

```text
Read skills/lessons-loop/SKILL.md and follow it for this task.
```

## Tests

The compute budgeting scripts need only Python 3.10 or later and run offline:

```bash
cd skills/reset-aware-compute-budgeting
python3 scripts/test_budget.py
python3 scripts/test_multidimensional.py
```

The capability improvement example also runs offline:

```bash
python3 skills/capability-improvement/scripts/demo.py
```

The remaining skills are written guides without automated tests.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md). Released under the [MIT License](LICENSE).

Made by Formora Lab / Goddess Aether Rose
