"""Synthetic controls for incomplete records and separately warranted duties."""
from dataclasses import dataclass
from datetime import date

def coverage_bounds(markers: int, entries: int, min_matches: int, max_matches: int):
    """Inclusive bounds on distinct observed people, assuming one row per person
    within each source, common scope and feasible overlap endpoints. People
    missed by both sources are outside the bounds.
    """
    if any(type(n) is not int for n in (markers, entries, min_matches, max_matches)):
        raise TypeError("integer counts required")
    if not 0 <= min_matches <= max_matches <= min(markers, entries):
        raise ValueError("impossible overlap")
    return markers + entries - max_matches, markers + entries - min_matches


@dataclass(frozen=True)
class Duty:
    case: str
    act: str
    owner: str
    revision: int
    due: date

    def __post_init__(self):
        if not all(x.strip() for x in (self.case, self.act, self.owner)) or self.revision < 0:
            raise ValueError("identify the case, act, responsible party and revision")


@dataclass(frozen=True)
class Receipt:
    duty: Duty
    completed: date
    evidence: str
    reviewed: bool


def outstanding(duties, receipts, as_of: date):
    """Assumes review and evidence supplied externally. Preserve late receipts
    separately for accountability. Silence leaves the item unresolved.
    """
    closed = {r.duty for r in receipts if r.reviewed is True
              and r.evidence.strip() and r.completed <= as_of}
    return frozenset(duties) - closed
