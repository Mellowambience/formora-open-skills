# Reference ledger

The simulated numbers are illustrative: 1,000 units freshly observed, 200 reserved, 800 optional. Agent A reserves 300, Agent B 250, Agent C 150, leaving 100 optional units. These are jobs against one shared pool, not three independent accounts. If 900 units are observed after a confirmed reset, optional capacity is 700 (900 minus 200 reserve), not 800 plus last cycle's unused 100. Credits and receipts survive the reset.

Suggested records:
- pool: stable pseudonymous pool ID, unit, cycle ID, limit/remaining nullable integers, observed_at, source, reset_at nullable, rollover yes/no/unknown, freshness, policy_version.
- job: unique job ID, pool/cycle, scoped agent identity, maximum units, purpose, status, approval, checkpoint reference; include observed use (nullable) and variance after completion.
- credit: unique independently verified outcome receipt, agent ID, points (1–10 illustration), artifact/test provenance, reviewer, time. Credits never enter the provider quota calculation.
- checkpoint: version/hash, scope, approved artifact locator, tests, limitations, next chunk, rollback.

The local allocator models a single serialized planner, using outstanding reservations as conservative commitments against a fresh balance. It deliberately lacks a real metering adapter, concurrent write lock, persistence, authoritative agent identity, automatic refunds or live execution. Production requires authenticated permission, deduplicated pool identities, atomic compare-and-reserve, idempotent receipts, reconciliation against actual provider evidence, expiry/recovery behavior and separate tests. Never claim that this model obtains provider tokens or proves a live quota.

## Provider adapter contract
An adapter reads authorized account-level balance/limit and per-request usage metadata when exposed, returning observed_at, source, quota dimension, unit, reset or unknown, and confidence. Use official tokenizers for model-specific input estimates where available; include maximum requested output, tool or reasoning units if the provider counts them. Estimates are not account quotas. Reconcile completed requests using actual reported usage and refresh the pool snapshot before new reservations; do not subtract already reflected consumption twice. If only request/message counts are exposed, reserve in those units. If the account-level budget is unavailable, report unknown and do not infer it from request token counts. For self-hosted compute, measure time, memory and storage separately. Disable optional allocations when measurements are stale, invalid or unavailable.
