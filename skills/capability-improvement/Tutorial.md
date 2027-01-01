# Build a universal capability improvement skill
A beginner-friendly walkthrough for any agent or coding assistant.

1. Create a directory named `capability-improvement` and a `SKILL.md` with YAML frontmatter: `name: capability-improvement` and a description that explains when to use it.
2. Define a contract. What should the capability do? Which inputs are allowed? What is the maximum budget? What proves success? Start with one narrow improvement.
3. Observe a baseline with authorized inputs and check source licenses. Write tests before building anything. Keep a separate evaluation set that you do not tune against.
4. Build a minimal independent alternative. In the bundled example, the original returns all records; the candidate keeps the first occurrence of each ID.
5. Run `python3 capability-improvement/scripts/demo.py` from the package's parent directory. The supplied deterministic demo produces 3/6 baseline cases, 6/6 candidate cases, 3/3 held-out cases and seven passing decision-gate assertions. Those scores are only for the toy test; they do not establish any provider's performance.
6. Adapt the role profile and repeat with your own authorized fixtures. Animation might measure identity and temporal coherence; engineering might measure correctness and failures. Do not compare incompatible metrics.
7. Save evidence and a rollback plan. Adopt only after the tests and permission gates pass. You can paste SKILL.md into any compatible agent's instructions or use its supported skill import mechanism.

The skill cannot grant a model access it didn't already have. No model weights, private prompts, quota bypasses or copying restricted assets are required.


[Watch the narrated tutorial](https://www.youtube.com/watch?v=nFSvgGWNpeo).
