"""Serialized example; no provider, account, network or persistent side effects."""
from dataclasses import dataclass, field
from budget import Pool

@dataclass
class Allocator:
    dimensions: dict[str,Pool]
    jobs: set[str] = field(default_factory=set)

    def reserve(self, job: str, requirements: dict[str,int]) -> bool:
        # All listed constraints are applicable independent dimensions, one entry per pool.
        if not isinstance(job,str) or not job or job in self.jobs or not self.dimensions:
            return False
        if set(requirements) != set(self.dimensions):
            return False
        if len({id(p) for p in self.dimensions.values()}) != len(self.dimensions):
            return False
        for k,p in self.dimensions.items():
            n=requirements[k]; free=p.headroom()
            if type(n) is not int or n <= 0 or free is None or n>free or job in p.reserved:
                return False
        # Atomic only in this single-threaded in-memory model; no concurrent calls.
        for k,p in self.dimensions.items(): p.reserved[job]=requirements[k]
        self.jobs.add(job)
        return True

def compare_efficiency(baseline: dict, candidate: dict):
    """Same predetermined cohort, per-task gates, all attempts counted; tokens comparable only."""
    if not baseline or baseline.keys()!=candidate.keys(): return {"verdict":"HOLD", "reason":"cohort mismatch"}
    for record in (baseline,candidate):
        for t,v in record.items():
            if (type(v.get("tokens")) is not int or v["tokens"] <= 0
                or type(v.get("accepted")) is not bool 
                or v.get("coverage_complete") is not True):
                return {"verdict":"HOLD","reason":"missing measured usage or attempt coverage"}
    if any(not v["accepted"] for v in candidate.values()):
        return {"verdict":"HOLD","reason":"quality gate failed"}
    base_tokens=sum(v["tokens"] for v in baseline.values())
    cand_tokens=sum(v["tokens"] for v in candidate.values())
    base_score=1000*sum(v["accepted"] for v in baseline.values())/base_tokens
    cand_score=1000*len(candidate)/cand_tokens
    # A quality gate alone cannot prescribe cost vs latency tradeoffs.
    return {"verdict":"CANDIDATE" if cand_score>base_score else "KEEP_BASELINE",
            "baseline_accepted_per_1000":base_score,"candidate_accepted_per_1000":cand_score,
            "baseline_tokens":base_tokens,"candidate_tokens":cand_tokens}
