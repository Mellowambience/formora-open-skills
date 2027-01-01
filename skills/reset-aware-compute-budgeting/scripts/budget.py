"""Offline, synthetic reference allocator. No network/storage/API side effects."""
from dataclasses import dataclass, field
from math import ceil

@dataclass
class Pool:
    cycle: str
    limit: int | None
    remaining: int | None
    fresh: bool
    reserved: dict[str,int] = field(default_factory=dict)
    earned: dict[str,int] = field(default_factory=dict)
    evidence_ids: set[str] = field(default_factory=set)

    def valid(self):
        return (self.fresh is True and type(self.limit) is int and
                type(self.remaining) is int and 0 <= self.remaining <= self.limit)

    def headroom(self):
        if not self.valid():
            return None
        return max(0, self.remaining - (self.limit + 4) // 5 - sum(self.reserved.values()))

    def reserve(self, job, units):
        free = self.headroom()
        if (not isinstance(job, str) or not job or job in self.reserved or
            type(units) is not int or units <= 0 or free is None or units > free):
            return False
        self.reserved[job] = units
        return True

    def receipt(self, agent, evidence_id, points, independently_verified):
        if (independently_verified is not True or not isinstance(agent,str) or not agent or
            not isinstance(evidence_id,str) or not evidence_id or evidence_id in self.evidence_ids
            or type(points) is not int or not 1 <= points <= 10):
            return False
        self.evidence_ids.add(evidence_id)
        self.earned[agent] = self.earned.get(agent,0) + points
        return True

    def reset(self, cycle, limit, remaining, fresh, reconciled):
        if (reconciled is not True or fresh is not True or not isinstance(cycle, str)
            or not cycle or cycle == self.cycle or type(limit) is not int or
            type(remaining) is not int or not 0 <= remaining <= limit):
            return False
        self.cycle, self.limit, self.remaining, self.fresh = cycle,limit,remaining,fresh
        self.reserved.clear()
        return True

if __name__ == "__main__":
    p=Pool("illustration-1",1000,1000,True)
    for name,units in [("Agent A",300),("Agent B",250),("Agent C",150)]:
        assert p.reserve(name,units)
    assert p.receipt("Agent A","synthetic-test-001",5,True)
    print("Synthetic units, not actual provider tokens")
    print("cycle 1:", p.reserved, "optional remaining:", p.headroom(), "credits:",p.earned)
    assert p.reset("illustration-2",1000,900,True,True)
    print("cycle 2: new observed remaining =",p.remaining,"optional remaining =",p.headroom(),"carried credits =",p.earned)
