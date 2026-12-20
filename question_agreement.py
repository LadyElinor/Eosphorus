"""Descriptive paired agreement for an explicitly frozen review assignment.

Question, packet and rubric identifiers are externally checked immutable
commitments. Equality here does not establish semantic equivalence, factual
accuracy, reader independence or the adequacy of any decision.
"""
from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum


class Label(Enum):
    SUPPORTED = "supported"
    EXCLUDED = "excluded"
    UNRESOLVED = "unresolved"
    CONFLICT = "conflict"


class Status(Enum):
    AGREE = "agree"
    DISAGREE = "disagree"
    MISSING = "missing comparable pair"


def _identifiers(*values: str) -> bool:
    return all(isinstance(v, str) and bool(v.strip()) and v == v.strip()
               for v in values)


@dataclass(frozen=True)
class Assignment:
    question_revision: str
    actor: str
    act: str
    object: str
    cutoff: str
    packet_revision: str
    rubric_revision: str

    def __post_init__(self):
        if not _identifiers(self.question_revision, self.actor, self.act,
                            self.object, self.cutoff, self.packet_revision,
                            self.rubric_revision):
            raise ValueError("assignment needs exact nonblank identifiers")


@dataclass(frozen=True)
class Reading:
    assignment: Assignment
    reader: str
    label: Label

    def __post_init__(self):
        if (not isinstance(self.assignment, Assignment) or
                not _identifiers(self.reader) or not isinstance(self.label, Label)):
            raise ValueError("reading needs an exact assignment, reader and label")


@dataclass(frozen=True)
class Agreement:
    outcomes: tuple[tuple[Assignment, Status], ...]
    agreements: int
    disagreements: int
    missing_pairs: int
    outside_rows: int

    @property
    def total(self) -> int:
        return len(self.outcomes)


def compare(assignments: Iterable[Assignment], left: str, right: str,
            readings: Iterable[Reading]) -> Agreement:
    """Count actual paired answers, retaining missing pairs in the target roster.

    A revised assignment needs its own two readings. Outside rows are not
    scored or silently relabelled. Conflicting duplicate returns on a target
    assignment must be resolved by a declared protocol before this comparison.
    """
    roster = tuple(assignments)
    if (not roster or any(not isinstance(a, Assignment) for a in roster) or
            len(set(roster)) != len(roster) or not _identifiers(left, right) or
            left == right):
        raise ValueError("distinct nonempty assignments and two distinct readers required")
    expected = set(roster)
    observed = {}
    outside = 0
    for row in readings:
        if not isinstance(row, Reading):
            raise ValueError("invalid reading")
        if row.assignment not in expected or row.reader not in (left, right):
            outside += 1
            continue
        key = row.assignment, row.reader
        if key in observed:
            raise ValueError("duplicate target reading; resolve before scoring")
        observed[key] = row.label
    outcomes = []
    for a in roster:
        l, r = observed.get((a, left)), observed.get((a, right))
        status = (Status.MISSING if l is None or r is None else
                  Status.AGREE if l == r else Status.DISAGREE)
        outcomes.append((a, status))
    return Agreement(tuple(outcomes),
                     sum(s == Status.AGREE for _, s in outcomes),
                     sum(s == Status.DISAGREE for _, s in outcomes),
                     sum(s == Status.MISSING for _, s in outcomes), outside)
