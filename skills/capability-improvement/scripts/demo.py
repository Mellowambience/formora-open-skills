"""Tiny reproducible synthetic example. No dependencies or external connections."""
from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class Record:
    id: str
    value: str

def baseline(records):
    return list(records)

def candidate(records):
    result = []
    seen = set()
    for r in records:
        if r.id not in seen:
            result.append(r)
            seen.add(r.id)
    return result

# Frozen contract: preserve first occurrence and input order, including empty input.
fixtures = [
    ("development", [Record("a","one"),Record("a","two"),Record("b","three")],
     [Record("a","one"),Record("b","three")]),
    ("development", [Record("x","one")], [Record("x","one")]),
    ("development", [], []),
    ("held-out", [Record("b","old"),Record("a","first"),Record("b","new"),Record("a","second")],
     [Record("b","old"),Record("a","first")]),
    ("held-out", [Record("C","upper"),Record("c","lower")],
     [Record("C","upper"),Record("c","lower")]),
    ("held-out", [Record("a",""),Record("a","filled")], [Record("a","")])
]
def score(fn: Callable):
    return [fn(list(source)) == expected for _, source, expected in fixtures]

def decide(b, c, *, rights=True, budget=True, authorization=True, evidence=True):
    if not (rights and budget and authorization):
        return "BLOCK"
    if not evidence:
        return "HOLD"
    if not all(c) or sum(c) <= sum(b):
        return "REVISE"
    return "APPROVE"

def main():
    b, c = score(baseline),score(candidate)
    print("Synthetic task: preserve first unique ID, keep input order")
    print(f"Baseline:  {sum(b)}/{len(b)} contract cases")
    print(f"Candidate: {sum(c)}/{len(c)} contract cases")
    print(f"Held-out:  {sum(c[3:])}/{len(c[3:])}")
    print("Verdict:   " + decide(b,c))
    assert decide(b,c) == "APPROVE"
    assert decide(b,c,rights=False) == "BLOCK"
    assert decide(b,c,budget=False) == "BLOCK"
    assert decide(b,c,authorization=False) == "BLOCK"
    assert decide(b,c,evidence=False) == "HOLD"
    assert decide(b,b) == "REVISE"
    assert decide(b,[True]*5+[False]) == "REVISE"
    print("7 decision-gate assertions passed")
    print("Scope: fixture correctness only. No provider evaluation, live deployment or measured speedup.")
if __name__ == "__main__":
    main()
