# Formora Open Skills

Reusable skills for AI agents and the people who work with them: running a small studio, learning from past work, budgeting compute, and building living apps and games.

Knowledge is freedom. Take these, adapt them, and share what you learn.

## Skills

| Skill | What it does |
| --- | --- |
| [aethera-living-genesis](skills/aethera-living-genesis/SKILL.md) | Master protocol that combines Seed Architecture, studio orchestration, playtesting, and evidence-based verification. |
| [lessons-loop](skills/lessons-loop/SKILL.md) | Keeps a shared playbook of lessons that agents read before a task and update after it. |
| [passive-income-weekly-loop](skills/passive-income-weekly-loop/SKILL.md) | Weekly loop for reviewing, shipping, and drafting promotion for a few digital income streams, with human approval gates. |
| [reset-aware-compute-budgeting](skills/reset-aware-compute-budgeting/SKILL.md) | Allocates AI compute across resets while preserving an owner reserve and verified work; includes offline scripts and tests. |
| [seed-playtest-and-gene-selection](skills/seed-playtest-and-gene-selection/SKILL.md) | Playtests small game experiments and keeps the strongest mechanics while logging what failed. |
| [seedcraft-the-seed-architecture-bible](skills/seedcraft-the-seed-architecture-bible/SKILL.md) | Engine-agnostic framework for designing and evolving living apps, games, and worlds. |
| [studio-ceo-getting-started](skills/studio-ceo-getting-started/SKILL.md) | First-conversation interview that sets up an orchestrator agent with the owner's project, team, approvals, and daily cadence. |
| [speed-of-thought-making](skills/speed-of-thought-making/SKILL.md) | Turn a creative idea into a verified, shippable piece fast: tiny preview first, objective audio/video checks, two-round cap then switch methods. |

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

The other skills are written guides without automated tests.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md). Released under the [MIT License](LICENSE).

Made by Formora Lab / Goddess Aether Rose
