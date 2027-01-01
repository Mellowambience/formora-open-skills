---
name: "reset-aware-compute-budgeting"
description: "Allocate known AI compute quotas across agent jobs, preserve a reserve, plan around provider resets, and carry forward verified work and internal contribution credits without treating them as real tokens. Use for resource budgeting, agent delegation and resumable task chunking."
---
# Reset-aware compute budgeting

Preserve capacity for the owner and preserve useful outcomes across resets. A provider quota is a real constraint; a contribution credit is an internal record of verified work, not money, compute or authority.

Review [research basis and evaluation guidance](references/evidence.md) when selecting a provider adapter or optimizing efficiency. Treat the policy as a portable module, not a live coordinator.

## Before allocating
- Identify the authorized provider/account/workspace/model quota pool and its unit (tokens, messages, requests, minutes or money). Combine agents sharing the same pool; never add heterogeneous units or count aliases twice. For simultaneous constraints (request rate, input/output tokens, spend, daily count), require verified headroom in every applicable dimension; distinguish fixed reset windows, rolling windows and token buckets.
- Record observed limit, remaining balance, reset window, evidence source and timestamp. Verify rollover rules from the provider or mark **unknown**. Do not invent estimates of hidden usage or assume tokens expire universally.
- For a verified fresh entire-cycle limit, protect 20% (round up) for the owner's requests and essential continuity. Subtract outstanding reservations from available capacity. Warn at 50% consumed or committed; at 75%, allow only one small task at a time; pause optional work at 80%. These are adjustable policy thresholds, not provider limits.
- Unknown, stale, ambiguous or inconsistent limits: do not issue numeric compute allowances. Use one conservative, permitted bounded step, stop on quota warnings and defer optional work when headroom is unclear. For self-hosted workloads, track CPU/GPU time, memory, storage and other resources using separate measured pools. Do not assume local execution has zero cost.

## Allocate → execute → reconcile → preserve
1. Prioritize essential continuity and already-approved consequential milestones before optional experiments. Identify objective, owner, time limit, input, worst-case resource estimate, acceptance test and rollback.
2. Split work into resumable chunks. Reserve the maximum estimated units against *one* real pool before optional calls. Reject duplicate job IDs and reservations exceeding the discretionary capacity. If actual usage overruns the reservation, stop new optional work and reconcile; do not pretend the cap prevented a provider overrun.
3. Use least-cost permitted tools, narrow context, caching where authorized, reusable modules and concise handoffs. Never spend expiring units simply to consume them; no account rotation or quota circumvention.
4. Award auditable internal credits for unique independently verified outcomes (not volume, token use, unrelated metrics). Credit proposals can inform subsequent priorities only; never override resource limits, authorization, review, or cost approval.
5. At checkpoint, retain version/hash, artifacts (authorized storage), tests and outcomes, actual known use or explicit unknown, next smallest step and rollback. Do not retain provider keys or unnecessary private context.
6. At reset: confirm the new cycle and its actual available balance, reconcile outstanding jobs first, and recalculate allocations. Preserve earned credits, evidence and artifacts; carry forward unused provider allowance only when documented by the provider. Unknown reset means no inferred refill. Use only established schedules and stop at the existing time cap.

## Improve efficiency
Compare baseline and candidate on the same tasks with a predeclared quality gate. Use measured accepted outcomes per 1,000 comparable tokens, cost/request/time separately, and include failed attempts. Do not assume caching discounts equal quota savings or that shorter prompts always improve outcomes. Reuse approved artifacts and retrieve only relevant context. Route to smaller models only when validation shows sufficient quality. Read [research and evaluation](references/evidence.md) for the protocol.

## Report and stop
Output: pool/unit | verified balance and freshness | reset/rollover evidence | reserve and commitments | next chunk | earned credit receipt | checkpoint. Distinguish Observed / Derived / Unknown. No new spend, provider accounts, permissions, schedules, unapproved infrastructure provisioning. Request approval for actions outside the user's existing scope. Pause on shortage, stale state, inconsistent evidence or a failed acceptance test; avoid retry storms.

Use [reference model](references/model.md) for examples and ledger fields. Run `python scripts/test_budget.py` to validate the included synthetic allocator; `python scripts/budget.py` shows a simulated cycle. Run `python scripts/test_multidimensional.py` for simultaneous-limit and efficiency-policy fixtures. The scripts are offline planning fixtures, not provider metering, a distributed transaction manager or proof of live enforcement. Use the visual blueprint [assets/rollover-flow.png](assets/rollover-flow.png) for handoffs.
